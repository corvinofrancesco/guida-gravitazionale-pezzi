#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simulazione fisica (MuJoCo) del pedone sulla guida ATTUALE (moduli B + C).

Uso (dalla radice del repo):
    simulazione/.venv/bin/python simulazione/simula.py            # griglia completa
    simulazione/.venv/bin/python simulazione/simula.py --rapido   # poche varianti

Per ogni variante (inclinazione × canale × attrito × masse) prova i tre orientamenti
del protocollo (README §9) più N lanci casuali, e classifica dove finisce il pedone.
Output in simulazione/risultati/ (non versionato):
    esiti.csv          un lancio per riga
    riepilogo.md       percentuali per variante
    traiettorie.json   lanci campione per il visualizzatore 3D

I risultati sono IPOTESI: attrito, rimbalzo e masse non sono misurati.
"""

import argparse
import csv
import itertools
import json
import math
import os
import time
from multiprocessing import Pool

import mujoco
import numpy as np

import modello

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, "risultati")

DURATA = 4.0          # s simulati per lancio
FPS = 50              # fotogrammi salvati per il visualizzatore
COS_DRITTO = math.cos(math.radians(15))


def _quat(R):
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, np.asarray(R, dtype=float).ravel())
    return q


def _rot_y(deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def posa_iniziale(tipo, p, rng):
    """(posizione mondo [m], rotazione mondo 3×3) del pedone. Terna rampa: x verso valle."""
    L = modello.CONFIG["rampa"]["lunghezza"]
    Rr = np.array(modello.rot_rampa(p["inclinazione"]))
    if tipo == "in_piedi":
        Rl, pl = np.eye(3), np.array([25.0 - L, 0, 0.5])
    elif tipo == "coricato_base_valle":      # asse base->testa verso monte
        Rl, pl = _rot_y(-90), np.array([63.5 - L, 0, 14.0])
    elif tipo == "coricato_base_monte":      # asse base->testa verso valle
        Rl, pl = _rot_y(90), np.array([15.0 - L, 0, 14.0])
    else:                                    # casuale: rotazione uniforme, lasciato cadere
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        Rl = np.zeros(9)
        mujoco.mju_quat2Mat(Rl, q)
        Rl = Rl.reshape(3, 3)
        centro = np.array([rng.uniform(25, 45) - L, rng.uniform(-3, 3), rng.uniform(26, 30)])
        pl = centro - Rl @ np.array([0, 0, 24.0])   # origine = centro base
    return Rr @ (pl * modello.MM), Rr @ Rl


def lancia(m, d, bid, tipo, p, rng, registra=False, tentativi=50):
    """Esegue un lancio; restituisce (esito, dettagli, fotogrammi)."""
    for _ in range(tentativi):
        mujoco.mj_resetData(m, d)
        pos, R = posa_iniziale(tipo, p, rng)
        d.qpos[0:3] = pos
        d.qpos[3:7] = _quat(R)
        mujoco.mj_forward(m, d)
        if all(d.contact[i].dist > -0.0005 for i in range(d.ncon)):
            break
    else:
        return "posa_impossibile", {}, []

    passi_fot = int(round(1.0 / FPS / m.opt.timestep))
    fot, fermo = [], 0.0
    t_fine = DURATA
    while d.time < DURATA:
        mujoco.mj_step(m, d, passi_fot)
        if registra:
            fot.append([round(float(v), 5) for v in np.concatenate([d.xpos[bid], d.xquat[bid]])])
        v = float(np.linalg.norm(d.qvel[0:3])) + 0.02 * float(np.linalg.norm(d.qvel[3:6]))
        fermo = fermo + 1.0 / FPS if v < 0.002 else 0.0
        if fermo >= 0.5:
            t_fine = float(d.time)
            break

    com = d.subtree_com[bid]
    asse_z = float(d.xmat[bid][8])            # componente verticale dell'asse del pezzo
    ids_b5 = {mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "striscia")}
    tocca_b5 = any(d.contact[i].geom1 in ids_b5 or d.contact[i].geom2 in ids_b5 for i in range(d.ncon))
    if com[2] < -0.01 or abs(com[1]) > 0.065:
        esito = "fuori_guida"
    elif com[0] > 0.0:
        esito = ("uscita_in_piedi" if asse_z > COS_DRITTO else
                 "uscita_capovolto" if asse_z < -COS_DRITTO else "uscita_coricato")
    else:
        esito = "fermo_sotto_B5" if tocca_b5 else "fermo_sulla_rampa"
    if fermo < 0.5 and esito.startswith("fermo"):
        esito = "lento_sulla_rampa"
    det = {"t": round(t_fine, 2), "x_mm": round(float(com[0]) * 1000, 1), "asse_z": round(asse_z, 3)}
    return esito, det, fot


def esegui_variante(arg):
    p, massa, attrito, n_casuali, seme, registra_tipi = arg
    m = mujoco.MjModel.from_xml_string(modello.mjcf(p, massa, attrito))
    d = mujoco.MjData(m)
    bid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "pedone")
    rng = np.random.default_rng(seme)
    righe, traiettorie = [], []
    tipi = ["in_piedi", "coricato_base_valle", "coricato_base_monte"] + ["casuale"] * n_casuali
    for k, tipo in enumerate(tipi):
        reg = tipo in registra_tipi
        esito, det, fot = lancia(m, d, bid, tipo, p, rng, registra=reg)
        riga = dict(p, massa=massa, attrito=attrito, lancio=k, tipo=tipo, esito=esito, **det)
        righe.append(riga)
        if reg:
            traiettorie.append({"variante": dict(p, massa=massa, attrito=attrito),
                                "tipo": tipo, "esito": esito, "fotogrammi": fot})
    return righe, traiettorie


def geometria_mondo(p):
    """Parallelepipedi della guida in terna mondo (per il visualizzatore)."""
    Rr = np.array(modello.rot_rampa(p["inclinazione"]))
    out = []
    for b in modello.geometria_guida(p):
        R = _rot_y(b["rot_y"])
        c = np.array(b["centro"])
        if b["terna"] == "rampa":
            R, c = Rr @ R, Rr @ c
        out.append({"codice": b["codice"], "nome": b["nome"],
                    "centro": [round(v, 2) for v in c], "mezze": list(b["mezze"]),
                    "quat": [round(float(v), 5) for v in _quat(R)]})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rapido", action="store_true", help="poche varianti, 10 lanci casuali")
    ap.add_argument("--casuali", type=int, default=40, help="lanci casuali per variante")
    ap.add_argument("--processi", type=int, default=os.cpu_count())
    ap.add_argument("--senza-b5", action="store_true", help="controprova: toglie la striscia B5")
    ap.add_argument("--soglia", type=float, default=3.0, help="altezza soglia in mm (0 = senza)")
    ap.add_argument("--uscita", default=OUT, help="cartella dei risultati")
    a = ap.parse_args()

    if a.rapido:
        griglia = dict(inclinazione=[20], canale=[34], attrito=[0.3], massa=["zavorrato"])
        a.casuali = 10
    else:
        griglia = dict(inclinazione=[15, 20, 25], canale=[30, 34, 38],
                       attrito=[0.25, 0.4, 0.6], massa=["zavorrato", "legno"])
    lavori = []
    for i, (inc, cw, mu, ma) in enumerate(itertools.product(*griglia.values())):
        p = {"inclinazione": inc, "canale": cw, "soglia_h": a.soglia, "b5": not a.senza_b5}
        # traiettorie salvate solo per alcune varianti (file leggero)
        campione = (cw == 34 and ma == "zavorrato" and mu in (0.25, 0.4))
        reg = {"in_piedi", "coricato_base_valle", "coricato_base_monte"} if campione else set()
        lavori.append((p, ma, mu, a.casuali, 1000 + i, reg))

    t0 = time.time()
    with Pool(a.processi) as pool:
        ris = pool.map(esegui_variante, lavori)
    righe = [r for rr, _ in ris for r in rr]
    traiettorie = [t for _, tt in ris for t in tt]
    print("lanci: %d in %.0f s" % (len(righe), time.time() - t0))

    cartella = a.uscita
    os.makedirs(cartella, exist_ok=True)
    campi = list(righe[0].keys())
    with open(os.path.join(cartella, "esiti.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campi)
        w.writeheader()
        w.writerows(righe)

    # riepilogo per variante e per tipo di lancio
    esiti = sorted({r["esito"] for r in righe})
    chiave = lambda r: (r["inclinazione"], r["canale"], r["attrito"], r["massa"])
    gruppi = {}
    for r in righe:
        gruppi.setdefault(chiave(r), []).append(r)
    md = ["# Riepilogo simulazione (guida attuale%s, soglia %g mm)" % (" SENZA B5" if a.senza_b5 else "", a.soglia), "",
          "Ipotesi, non validazione. Lanci casuali per variante: %d." % a.casuali, "",
          "## Protocollo (3 orientamenti) e lanci casuali", "",
          "| incl. | canale | attrito | masse | in piedi | coricato base valle | coricato base monte | casuali: "
          + " / ".join(esiti) + " |",
          "|---|---|---|---|---|---|---|---|"]
    for k in sorted(gruppi):
        g = gruppi[k]
        det = {r["tipo"]: r["esito"] for r in g if r["tipo"] != "casuale"}
        cas = [r["esito"] for r in g if r["tipo"] == "casuale"]
        conta = " / ".join(str(cas.count(e)) for e in esiti)
        md.append("| %s° | %s | %s | %s | %s | %s | %s | %s |" % (
            k[0], k[1], k[2], k[3], det.get("in_piedi"), det.get("coricato_base_valle"),
            det.get("coricato_base_monte"), conta))
    tot = {e: sum(1 for r in righe if r["esito"] == e) for e in esiti}
    md += ["", "## Totale", ""] + ["- %s: %d (%.0f%%)" % (e, n, 100 * n / len(righe)) for e, n in tot.items()]
    with open(os.path.join(cartella, "riepilogo.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    geom = {}
    for t in traiettorie:
        inc = t["variante"]["inclinazione"]
        if inc not in geom:
            geom[inc] = geometria_mondo(dict(t["variante"]))
    pedone = {"profilo": modello.PROFILO_PEDONE, "testa": modello.TESTA}
    with open(os.path.join(cartella, "traiettorie.json"), "w", encoding="utf-8") as f:
        json.dump({"fps": FPS, "pedone": pedone, "geometria": geom, "lanci": traiettorie}, f)
    print("\n".join(md[-len(tot) - 1:]))


if __name__ == "__main__":
    main()
