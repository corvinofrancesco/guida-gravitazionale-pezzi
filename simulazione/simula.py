#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simulazione fisica (MuJoCo) dei sei pezzi sulla guida (moduli B + C).

Uso (dalla radice del repo):
    simulazione/.venv/bin/python simulazione/simula.py            # griglia completa
    simulazione/.venv/bin/python simulazione/simula.py --rapido   # una variante, prova veloce
    simulazione/.venv/bin/python simulazione/simula.py --pezzi pedone,re --inclinazioni 20,25 \
        --canali 38 --override simulazione/varianti/esempio.json --uscita simulazione/risultati/prova

Per ogni variante (inclinazione × canale × attrito) e per ogni pezzo e massa
(piombato / spiombato) prova i tre orientamenti del protocollo (README §9) più N lanci
casuali, e classifica dove finisce il pezzo.
Materiali: `--attriti` = attrito uniforme per pezzo e guida (modello del cartone, default);
`--attriti-pla F/P,...` = guida in PLA con attrito feltro–PLA (F) e plastica–PLA (P), e
`--basi feltro,plastica` = base con feltro o senza (stessi lanci, confronto appaiato).
`--override` applica in memoria modifiche a CONFIG (file JSON annidato come CONFIG) e, sotto
la chiave "stampa", ai parametri della guida stampata (modello.STAMPA: spessore delle
pareti, raccordo, pendenza dell'uscita, guide continue, smorzamento): genera_svg.py non
viene toccato.
Output nella cartella di uscita (non versionata):
    esiti.csv          un lancio per riga (con arriva_fondo e distanza_fermo_mm)
    riepilogo.md       classifica delle varianti su tutti i pezzi + dettaglio per pezzo
    traiettorie.json   lanci campione del pedone per il visualizzatore 3D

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


def posa_iniziale(tipo, p, pezzo, rng):
    """(posizione mondo [m], rotazione mondo 3×3) del pezzo. Terna rampa: x verso valle."""
    L = modello.CONFIG["rampa"]["lunghezza"]
    H, R = modello.ingombro(pezzo)
    Rr = np.array(modello.rot_rampa(p["inclinazione"]))
    if tipo == "in_piedi":
        Rl, pl = np.eye(3), np.array([10.0 + modello.diametro_base(pezzo) / 2 - L, 0, 0.5])
    elif tipo == "coricato_base_valle":      # asse base->testa verso monte
        Rl, pl = _rot_y(-90), np.array([15.0 + H - L, 0, R + 0.5])
    elif tipo == "coricato_base_monte":      # asse base->testa verso valle
        Rl, pl = _rot_y(90), np.array([15.0 - L, 0, R + 0.5])
    else:                                    # casuale: rotazione uniforme, lasciato cadere
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        Rl = np.zeros(9)
        mujoco.mju_quat2Mat(Rl, q)
        Rl = Rl.reshape(3, 3)
        centro = np.array([rng.uniform(10, 30) + H / 2 - L, rng.uniform(-3, 3),
                           rng.uniform(2, 6) + H / 2])
        pl = centro - Rl @ np.array([0, 0, H / 2])   # origine = centro base
    return Rr @ (pl * modello.MM), Rr @ Rl


def fronte_pezzo(m, d, geoms, u):
    """Coordinata (m) lungo la direzione unitaria `u` del punto del pezzo più avanzato
    (funzione di supporto di sfere, cilindri e parallelepipedi)."""
    fronte = -1e9
    for g in geoms:
        c = d.geom_xpos[g]
        R = d.geom_xmat[g].reshape(3, 3)
        sz = m.geom_size[g]
        if m.geom_type[g] == mujoco.mjtGeom.mjGEOM_SPHERE:
            v = c @ u + sz[0]
        elif m.geom_type[g] == mujoco.mjtGeom.mjGEOM_CYLINDER:
            a = float(R[:, 2] @ u)
            v = c @ u + sz[1] * abs(a) + sz[0] * math.sqrt(max(0.0, 1.0 - a * a))
        else:
            v = c @ u + sum(sz[i] * abs(float(R[:, i] @ u)) for i in range(3))
        fronte = max(fronte, float(v))
    return fronte


def lancia(m, d, bid, tipo, p, pezzo, rng, registra=False, tentativi=50):
    """Esegue un lancio; restituisce (esito, dettagli, fotogrammi).
    «instabile»: MuJoCo ha azzerato i dati per instabilità numerica.
    «non_entra»: in nessuno dei tentativi il pezzo trova posto all'ingresso senza
    compenetrare la guida (es. base più larga del canale, pezzo più alto di B5).
    La zona d'uscita comincia DOPO il raccordo: un pezzo fermo sul raccordo è
    «fermo_sulla_rampa» (bloccante). Dettagli: «fondo» = 1 se il pezzo arriva in fondo,
    cioè finisce nella zona d'uscita a non più di metà base + 5 mm dal fermo (un pezzo in
    piedi ha il centro della base entro un diametro di base + 5 mm dal fermo)."""
    for _ in range(tentativi if tipo == "casuale" else 1):
        mujoco.mj_resetData(m, d)
        pos, R = posa_iniziale(tipo, p, pezzo, rng)
        d.qpos[0:3] = pos
        d.qpos[3:7] = _quat(R)
        mujoco.mj_forward(m, d)
        if all(d.contact[i].dist > -0.0005 for i in range(d.ncon)):
            break
    else:
        return "non_entra", {}, []

    passi_fot = int(round(1.0 / FPS / m.opt.timestep))
    fot, fermo = [], 0.0
    t_fine = DURATA
    while d.time < DURATA:
        t_prec = d.time
        mujoco.mj_step(m, d, passi_fot)
        if d.time < t_prec:      # MuJoCo ha azzerato i dati (instabilità numerica): senza questo
            return "instabile", {}, []      # controllo il ciclo non finirebbe più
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
    # baricentro nella terna dell'uscita (coincide con il mondo se l'uscita è orizzontale)
    phi = math.radians(modello.STAMPA["pendenza_uscita"])
    if phi:
        xu = math.cos(phi) * com[0] - math.sin(phi) * com[2]
        zu = math.sin(phi) * com[0] + math.cos(phi) * com[2]
    else:
        xu, zu = com[0], com[2]
    inizio_uscita = modello.raccordo(p["inclinazione"])[2] * modello.MM   # 0 con lo spigolo vivo
    if zu < -0.01 or abs(com[1]) > 0.065:
        esito = "fuori_guida"
    elif xu > inizio_uscita:
        esito = ("uscita_in_piedi" if asse_z > COS_DRITTO else
                 "uscita_capovolto" if asse_z < -COS_DRITTO else "uscita_coricato")
    else:
        esito = "fermo_sotto_B5" if tocca_b5 else "fermo_sulla_rampa"
    if fermo < 0.5 and esito.startswith("fermo"):
        esito = "lento_sulla_rampa"
    # arriva in fondo: distanza tra il fermo e il punto del pezzo più a valle
    u = np.array([math.cos(phi), 0.0, -math.sin(phi)])
    geoms = [g for g in range(m.ngeom) if m.geom_bodyid[g] == bid and m.geom_contype[g]]
    dist = modello.CONFIG["uscita_C"]["lunghezza"] - fronte_pezzo(m, d, geoms, u) / modello.MM
    fondo = int(esito.startswith("uscita") and dist <= modello.diametro_base(pezzo) / 2 + 5.0)
    det = {"t": round(t_fine, 2), "x_mm": round(float(com[0]) * 1000, 1), "asse_z": round(asse_z, 3),
           "fondo": fondo, "dist_fermo_mm": round(dist, 1)}
    return esito, det, fot


def etichetta_attrito(attrito):
    """Valore della colonna «attrito»: il numero (attrito uniforme) o «feltro/plastica»."""
    return attrito if not isinstance(attrito, tuple) else "%g/%g" % attrito


def esegui_variante(arg):
    p, pezzo, massa, attrito, base, n_casuali, seme, registra_tipi, override = arg
    modello.applica_override(override)
    m = mujoco.MjModel.from_xml_string(modello.mjcf(p, pezzo, massa, attrito, base))
    d = mujoco.MjData(m)
    bid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "pezzo")
    rng = np.random.default_rng(seme)
    righe, traiettorie = [], []
    tipi = ["in_piedi", "coricato_base_valle", "coricato_base_monte"] + ["casuale"] * n_casuali
    for k, tipo in enumerate(tipi):
        reg = tipo in registra_tipi
        esito, det, fot = lancia(m, d, bid, tipo, p, pezzo, rng, registra=reg)
        riga = dict(p, attrito=etichetta_attrito(attrito), base=base, pezzo=pezzo, massa=massa,
                    lancio=k, tipo=tipo, esito=esito,
                    t=det.get("t", ""), x_mm=det.get("x_mm", ""), asse_z=det.get("asse_z", ""),
                    arriva_fondo=det.get("fondo", 0), distanza_fermo_mm=det.get("dist_fermo_mm", ""))
        righe.append(riga)
        if reg:
            traiettorie.append({"variante": dict(p, massa=massa, attrito=attrito, pezzo=pezzo),
                                "tipo": tipo, "esito": esito, "fotogrammi": fot})
    return righe, traiettorie


def geometria_mondo(p):
    """Parallelepipedi della guida in terna mondo (per il visualizzatore)."""
    Rr = np.array(modello.rot_rampa(p["inclinazione"]))
    Ru = _rot_y(modello.STAMPA["pendenza_uscita"])
    out = []
    for b in modello.geometria_guida(p):
        R = _rot_y(b["rot_y"])
        c = np.array(b["centro"])
        if b["terna"] == "rampa":
            R, c = Rr @ R, Rr @ c
        elif b["terna"] == "uscita":
            R, c = Ru @ R, Ru @ c
        out.append({"codice": b["codice"], "nome": b["nome"],
                    "centro": [round(v, 2) for v in c], "mezze": list(b["mezze"]),
                    "quat": [round(float(v), 5) for v in _quat(R)]})
    return out


def _numero(v):
    x = float(v)
    return int(x) if x.is_integer() else x


def _lista(testo, tipo=_numero):
    return [tipo(v.strip()) for v in testo.split(",") if v.strip()]


def _pct(n, tot):
    return "—" if tot == 0 else "%.0f%%" % (100.0 * n / tot)


BLOCCANTI = ("fermo_sotto_B5", "fermo_sulla_rampa", "lento_sulla_rampa")


def intervallo95(k, n):
    """Intervallo di Wilson al 95% (frazioni) per k successi su n lanci. Il «±5 punti» usato
    prima era circa un errore standard: a n = 43 il 95% è ±15 punti per p ≈ 50%."""
    if n == 0:
        return 0.0, 0.0
    z, p = 1.96, k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, c - h), min(1.0, c + h)


def in_piedi_e_fondo(r):
    """Metrica primaria: in piedi all'uscita E arrivato vicino al fermo. Un pezzo in piedi
    ma fermo a metà del piano d'uscita ostruirebbe il successivo."""
    return r["esito"] == "uscita_in_piedi" and int(r["arriva_fondo"]) == 1


def descrivi_modello(griglia, verifiche):
    """Righe del riepilogo che descrivono materiali e parametri di STAMPA."""
    S = modello.STAMPA
    if griglia["base"] == ["uniforme"]:
        mat = "- Materiali: attrito uniforme (stesso valore per pezzo e guida, modello del cartone)"
    else:
        mat = ("- Materiali: guida in PLA; attrito «feltro/plastica» = feltro–PLA / plastica–PLA; "
               "base del pezzo: %s (senza feltro = stessa geometria, attrito della plastica)"
               % ", ".join(griglia["base"]))
    righe = [mat, "- Stampa: pareti %g mm · raccordo R %g mm · uscita %g° · guide %s · "
             "smorzamento del contatto %g%s" % (
                 S["spessore_parete"], S["raggio_raccordo"], S["pendenza_uscita"],
                 "continue" if S["guide_continue"] else "come la sagoma in cartone (B3 fino a L-30)",
                 S["smorzamento_contatto"],
                 " · gradino al giunto %+g mm a %g mm dall'ingresso" % (S["gradino_giunto"], S["posizione_giunto"])
                 if S["gradino_giunto"] else "")]
    for inc, v in sorted(verifiche.items()):
        righe.append("- Raccordo a %s°: T %.1f mm, %d corde, scostamento massimo dal profilo ideale "
                     "%.3f mm, fondo e guide senza interruzioni" % (inc, v["T"], v["corde"], v["scostamento_mm"]))
    return righe


def scrivi_riepilogo(righe, a, override, griglia, verifiche=None):
    """Riepilogo in Markdown: classifica delle varianti su tutti i pezzi, poi dettaglio."""
    pezzi = [z for z in modello.ORDINE_PEZZI if z in griglia["pezzo"]]
    materiali = griglia["base"] != ["uniforme"]
    var = lambda r: (r["inclinazione"], r["canale"], r["attrito"], r["base"])
    G = {}
    for r in righe:
        G.setdefault((var(r), r["pezzo"], r["massa"]), []).append(r)

    def quota(v, z, ma, esito="uscita_in_piedi"):
        g = G.get((v, z, ma), [])
        return sum(1 for r in g if r["esito"] == esito), len(g)

    md = ["# Riepilogo simulazione", "",
          "> **Ipotesi, non validazione.** Forme intermedie, masse, attrito e rimbalzo dei pezzi "
          "non sono misurati. I numeri indicano tendenze da confermare con prove fisiche "
          "(`dati/prove_guida.csv`).", "",
          "- Guida: B5 %s, soglia %g mm" % ("assente" if a.senza_b5 else "presente", a.soglia),
          "- Override di CONFIG: %s" % ("`" + json.dumps(override, ensure_ascii=False) + "`" if override else "nessuno")]
    md += descrivi_modello(griglia, verifiche or {})
    n_lanci = 3 + a.casuali
    lo, hi = intervallo95(n_lanci // 2, n_lanci)
    md += ["- Pezzi: %s · masse: %s" % (", ".join(pezzi), ", ".join(griglia["massa"])),
           "- Lanci per variante e pezzo: 3 del protocollo + %d casuali (%d). Intervallo binomiale al 95%% "
           "per una percentuale vicina al 50%%: circa ±%.0f punti (non «±5»: quello è un errore standard); "
           "differenze minori non vanno lette come effetti. Le varianti confrontate usano gli stessi semi "
           "(confronto appaiato)%s." % (a.casuali, n_lanci, 100 * (hi - lo) / 2,
                                        "; semi spostati di %d (campione indipendente da altre corse)" % a.semi_offset
                                        if a.semi_offset else ""), ""]

    varianti = sorted({var(r) for r in righe})
    ha_piombati = "piombato" in griglia["massa"]
    ma_ref = "piombato" if ha_piombati else griglia["massa"][0]
    righe_cl = []
    for v in varianti:
        pc, pf = [], []
        for z in pezzi:
            n, t = quota(v, z, ma_ref)
            nf = sum(1 for r in G.get((v, z, ma_ref), []) if in_piedi_e_fondo(r))
            pc.append(n / t if t else 0.0)
            pf.append(nf / t if t else 0.0)
        # spiombati bloccanti: media sui pezzi e pezzo peggiore
        bl_pz = []
        for z in pezzi:
            g = G.get((v, z, "spiombato"), [])
            if g:
                bl_pz.append(sum(1 for r in g if r["esito"] in BLOCCANTI) / len(g))
        fondo = {ma: (sum(int(r["arriva_fondo"]) for r in righe if var(r) == v and r["massa"] == ma),
                      sum(1 for r in righe if var(r) == v and r["massa"] == ma)) for ma in griglia["massa"]}
        i_min = min(range(len(pezzi)), key=lambda i: pf[i])
        nt = quota(v, pezzi[i_min], ma_ref)[1]
        ic = intervallo95(round(pf[i_min] * nt), nt)
        righe_cl.append((min(pf), sum(pf) / len(pf), v, pc, pf, bl_pz, fondo, ic, min(pc)))
    righe_cl.sort(key=lambda x: (-x[0], -x[1]))
    col_base = "base | " if materiali else ""
    md += ["## Classifica delle varianti (pezzi %s)" % ("piombati" if ma_ref == "piombato" else "spiombati"), "",
           "Metrica primaria: **in piedi e arrivati in fondo** (nella cella: *in piedi all'uscita / in piedi "
           "e in fondo*). *In fondo* = finiti nella zona d'uscita a non più di metà base + 5 mm dal fermo: un "
           "pezzo in piedi ma fermo a metà del piano d'uscita ostruirebbe il successivo. Ordinata per il "
           "pezzo peggiore (*minimo*, con intervallo al 95%), poi per la media. *Spiombati bloccanti* = lanci "
           "di pezzi senza piombo rimasti fermi nella guida, raccordo compreso: media sui pezzi (pezzo "
           "peggiore).", "",
           "| incl. | canale | attrito | " + col_base + " | ".join(pezzi)
           + " | minimo in piedi | minimo in piedi e in fondo (IC 95%) | media in piedi e in fondo | "
           "spiombati bloccanti | " + " | ".join("in fondo %s" % ma for ma in griglia["massa"]) + " |",
           "|---|---|---|" + ("---|" if materiali else "") + "---|" * len(pezzi) + "---|---|---|---|"
           + "---|" * len(griglia["massa"])]
    for mf, me, v, pc, pf, bl_pz, fondo, ic, mp in righe_cl:
        bl = "%.1f%% (%.0f%%)" % (100 * sum(bl_pz) / len(bl_pz), 100 * max(bl_pz)) if bl_pz else "—"
        md.append("| %s° | %s | %s | %s%s | %.0f%% | **%.0f%%** [%.0f–%.0f] | %.0f%% | %s | %s |" % (
            v[0], v[1], v[2], (v[3] + " | ") if materiali else "",
            " | ".join("%.0f / %.0f" % (100 * x, 100 * y) for x, y in zip(pc, pf)), 100 * mp,
            100 * mf, 100 * ic[0], 100 * ic[1], 100 * me,
            bl, " | ".join(_pct(*fondo[ma]) for ma in griglia["massa"])))

    md += ["", "## Dettaglio per pezzo", ""]
    esiti = sorted({r["esito"] for r in righe})
    for z in pezzi:
        H, R = modello.ingombro(z)
        md += ["### %s (H %.1f mm · base %.1f mm)" % (z, H, modello.diametro_base(z)), "",
               "| massa | " + col_base + " | ".join(e.replace("_", " ") for e in esiti) + " | in fondo | in piedi e in fondo |",
               "|---|" + ("---|" if materiali else "") + "---|" * len(esiti) + "---|---|"]
        for ma in griglia["massa"]:
            for ba in griglia["base"]:
                g = [r for r in righe if r["pezzo"] == z and r["massa"] == ma and r["base"] == ba]
                md.append("| %s | %s%s | %s | %s |" % (
                    ma, (ba + " | ") if materiali else "",
                    " | ".join(_pct(sum(1 for r in g if r["esito"] == e), len(g)) for e in esiti),
                    _pct(sum(int(r["arriva_fondo"]) for r in g), len(g)),
                    _pct(sum(1 for r in g if in_piedi_e_fondo(r)), len(g))))
        # protocollo nella migliore variante per questo pezzo
        best = max(varianti, key=lambda v: sum(1 for r in G.get((v, z, ma_ref), []) if in_piedi_e_fondo(r)))
        n, t = quota(best, z, ma_ref)
        det = {r["tipo"]: r["esito"] for r in G.get((best, z, ma_ref), []) if r["tipo"] != "casuale"}
        md += ["", "Migliore variante (%s, per in piedi e in fondo): %s°, canale %s, attrito %s%s → in piedi all'uscita %d/%d. "
               "Protocollo: in piedi → %s · base a valle → %s · base a monte → %s." % (
                   ma_ref, best[0], best[1], best[2], (", base " + best[3]) if materiali else "",
                   n, t, det.get("in_piedi"), det.get("coricato_base_valle"), det.get("coricato_base_monte"))]
        larghi = sorted({r["canale"] for r in righe if r["canale"] < modello.diametro_base(z)})
        if larghi:
            md.append("Avviso: base %.1f mm più larga dei canali %s mm: in piedi non entra."
                      % (modello.diametro_base(z), ", ".join("%g" % c for c in larghi)))
        md.append("")
    tot = {e: sum(1 for r in righe if r["esito"] == e) for e in esiti}
    md += ["## Totale", ""] + ["- %s: %d (%.0f%%)" % (e, n, 100 * n / len(righe)) for e, n in tot.items()]
    return md


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rapido", action="store_true", help="una variante (20°, canale 34, attrito 0,25), 10 lanci casuali")
    ap.add_argument("--pezzi", default="tutti", help="es. pedone,re (default: tutti e sei)")
    ap.add_argument("--masse", default="piombato,spiombato", help="piombato e/o spiombato")
    ap.add_argument("--inclinazioni", default="15,20,25", help="gradi, separati da virgola")
    ap.add_argument("--canali", default="30,34,38", help="larghezze del canale in mm")
    ap.add_argument("--attriti", help="attrito UNIFORME (pezzo e guida, modello del cartone): "
                    "coefficienti separati da virgola (default 0.25,0.4)")
    ap.add_argument("--attriti-pla", help="modello dei materiali (guida in PLA): coppie "
                    "feltro/plastica separate da virgola, es. 0.20/0.30,0.35/0.50")
    ap.add_argument("--basi", help="con --attriti-pla: stato della base, feltro e/o plastica "
                    "(feltro mancante); default feltro,plastica")
    ap.add_argument("--casuali", type=int, default=40, help="lanci casuali per variante")
    ap.add_argument("--override", help="file JSON con valori di CONFIG (e, sotto \"stampa\", di "
                    "STAMPA) da sovrascrivere in memoria")
    ap.add_argument("--semi-offset", type=int, default=0, help="somma questo numero ai semi dei lanci "
                    "casuali (default 0 = stessi lanci delle campagne precedenti; un valore diverso "
                    "dà un campione indipendente, per verificare una variante scelta su altri semi)")
    ap.add_argument("--processi", type=int, default=os.cpu_count())
    ap.add_argument("--senza-b5", action="store_true", help="toglie la striscia B5")
    ap.add_argument("--soglia", type=float, default=3.0, help="altezza soglia in mm (0 = senza)")
    ap.add_argument("--uscita", default=OUT, help="cartella dei risultati")
    a = ap.parse_args()

    override = {}
    if a.override:
        with open(a.override, encoding="utf-8") as f:
            override = json.load(f)
        override.pop("_note", None)
        try:
            modello.applica_override(override)   # verifica subito le chiavi
        except (KeyError, TypeError) as e:
            ap.error(str(e))
    pezzi = modello.ORDINE_PEZZI if a.pezzi == "tutti" else _lista(a.pezzi, str)
    for z in pezzi:
        if z not in modello.PEZZI:
            ap.error("pezzo sconosciuto: %s (validi: %s)" % (z, ", ".join(modello.ORDINE_PEZZI)))
    masse = _lista(a.masse, str)
    for ma in masse:
        if ma not in modello.MASSE:
            ap.error("massa sconosciuta: %s (valide: %s)" % (ma, ", ".join(modello.MASSE)))
    # materiali: attrito uniforme (come prima) oppure coppie feltro/plastica sul PLA
    if a.attriti_pla:
        if a.attriti:
            ap.error("usare --attriti (uniforme) oppure --attriti-pla (materiali), non entrambi")
        try:
            attriti = [tuple(float(x) for x in c.split("/")) for c in _lista(a.attriti_pla, str)]
        except ValueError:
            attriti = [()]
        if any(len(c) != 2 for c in attriti):
            ap.error("--attriti-pla: coppie feltro/plastica, es. 0.20/0.30,0.35/0.50")
        basi = _lista(a.basi or ",".join(modello.BASI), str)
        for ba in basi:
            if ba not in modello.BASI:
                ap.error("base sconosciuta: %s (valide: %s)" % (ba, ", ".join(modello.BASI)))
    else:
        if a.basi:
            ap.error("--basi vale solo con --attriti-pla")
        attriti, basi = _lista(a.attriti or "0.25,0.4"), ["uniforme"]
    if a.rapido:
        griglia = dict(inclinazione=[20], canale=[34], attrito=attriti[:1] if a.attriti_pla else [0.25],
                       pezzo=pezzi, massa=masse)
        a.casuali = 10
    else:
        griglia = dict(inclinazione=_lista(a.inclinazioni), canale=_lista(a.canali),
                       attrito=attriti, pezzo=pezzi, massa=masse)
    # controllo geometrico del raccordo (scostamento dal profilo ideale < 0,1 mm, nessuna fessura)
    verifiche = {}
    for inc in griglia["inclinazione"]:
        try:
            v = modello.verifica_raccordo({"inclinazione": inc, "canale": griglia["canale"][0],
                                           "soglia_h": a.soglia, "b5": not a.senza_b5})
        except ValueError as e:
            ap.error(str(e))
        if v is None:
            continue
        if max(v["scostamento_mm"], v["fondo_scoperto_mm"], v["guide_scoperte_mm"],
               v["faccia_interna_guide_mm"]) >= 0.1:
            raise SystemExit("raccordo non conforme a %s°: %s" % (inc, v))
        verifiche[inc] = v
    # Semi: uno per (inclinazione, canale, attrito, pezzo, massa), come prima; le basi
    # «feltro» e «plastica» usano lo stesso seme (stessi lanci: confronto appaiato).
    lavori = []
    for i, (inc, cw, mu, pz, ma) in enumerate(itertools.product(*griglia.values())):
        p = {"inclinazione": inc, "canale": cw, "soglia_h": a.soglia, "b5": not a.senza_b5}
        # traiettorie salvate solo per il pedone piombato, canale 34, attrito uniforme 0,25 o 0,4
        # (il visualizzatore conosce solo questi: con --attriti-pla non si salva nulla)
        campione = (pz == "pedone" and cw == 34 and ma == "piombato" and not isinstance(mu, tuple)
                    and mu in (0.25, 0.4))
        reg = {"in_piedi", "coricato_base_valle", "coricato_base_monte"} if campione else set()
        for ba in basi:
            lavori.append((p, pz, ma, mu, ba, a.casuali, 1000 + a.semi_offset + i, reg, override))
    griglia["base"] = basi

    t0 = time.time()
    print("varianti × pezzi × masse × basi: %d · lanci previsti: %d" % (len(lavori), len(lavori) * (3 + a.casuali)))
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

    md = scrivi_riepilogo(righe, a, override, griglia, verifiche)
    with open(os.path.join(cartella, "riepilogo.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    if not traiettorie:
        print("traiettorie.json: nessun lancio campione (il visualizzatore vale solo con --attriti "
              "uniforme, canale 34)")
    geom = {}
    for t in traiettorie:
        inc = t["variante"]["inclinazione"]
        if inc not in geom:
            geom[inc] = geometria_mondo(dict(t["variante"]))
    pedone = {"profilo": modello.PROFILO_PEDONE, "testa": modello.TESTA}
    with open(os.path.join(cartella, "traiettorie.json"), "w", encoding="utf-8") as f:
        json.dump({"fps": FPS, "pedone": pedone, "geometria": geom, "lanci": traiettorie}, f)
    i = md.index("## Dettaglio per pezzo")
    print("\n".join(md[:min(i, 30)]))
    print("riepilogo completo:", os.path.join(cartella, "riepilogo.md"))


if __name__ == "__main__":
    main()
