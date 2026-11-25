#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modello 3D (MuJoCo) della guida: geometria letta da CONFIG di genera_svg.py,
sei pezzi ricostruiti dalle misure in dati/misure_pezzi_torneo.csv.

Convenzioni:
- tutte le misure interne sono in mm; nel file MJCF si convertono in metri;
- terna «rampa»: origine al bordo di USCITA della rampa, sul piano; x verso valle
  (l'ingresso sta a x = -lunghezza), y trasversale, z normale al piano;
- terna «mondo»: origine coincidente, z verticale, x verso valle;
- terna «uscita»: origine coincidente, piano di uscita C a z = 0 (coincide con «mondo»
  se l'uscita è orizzontale, altrimenti è ruotata di STAMPA["pendenza_uscita"]).
L'origine comune è il VERTICE, cioè l'intersezione dei piani di rampa e uscita: con il
raccordo (STAMPA["raggio_raccordo"] > 0) l'arco sostituisce lo spigolo e i due piani
finiscono ai punti di tangenza, a distanza T dal vertice (vedi raccordo()).

Guida in cartone (default) o stampata in PLA: i parametri che CONFIG non ha (spessore
delle pareti, raccordo, pendenza dell'uscita, smorzamento del contatto, feltro) stanno
in STAMPA e si sovrascrivono con la chiave "stampa" del file di override.

Questo è un modello: attrito, rimbalzo e distribuzione delle masse sono IPOTESI.
I risultati indicano tendenze da verificare con prove fisiche, non validano nulla.
"""

import math
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, RADICE)
from genera_svg import CONFIG  # noqa: E402  (unica fonte delle misure)

MM = 0.001
SPESSORE_CARTONE = 3.0  # cartone ondulato a onda singola (inventario): spessore delle sagome

# ---------------------------------------------------------------- parametri di stampa
# Parametri della guida stampata in PLA che NON esistono in CONFIG di genera_svg.py.
# Si sovrascrivono in memoria dallo stesso file JSON di --override, sotto la chiave
# "stampa" (chiavi sconosciute = errore). I default riproducono la guida in cartone delle
# campagne precedenti: a parità di semi, stessi lanci e stessi esiti.
STAMPA_DEFAULT = {
    "spessore_parete": SPESSORE_CARTONE,  # mm: piani, pareti e guide (PLA: es. 2,4); le
                                          # facce interne restano dove sono
    "raggio_raccordo": 0.0,       # mm: arco tangente tra rampa e uscita C (0 = spigolo vivo)
    "pendenza_uscita": 0.0,       # gradi verso valle del piano d'uscita C (0 = orizzontale)
    "guide_continue": False,      # True: guide B3 fino al raccordo, senza il tratto scoperto
                                  # di 30 mm della sagoma in cartone (lasciato per la soglia)
    "smorzamento_contatto": 1.0,  # rapporto di smorzamento del contatto (solref): 1 = critico,
                                  # quasi niente rimbalzo; 0,5 = un po' di rimbalzo (PLA più
                                  # rigido). Ammesso 0,5-2: sotto, MuJoCo crea energia
    "spessore_feltro": 1.0,       # mm: disco sotto la base (solo nel modello dei materiali)
    "gradino_giunto": 0.0,        # mm: giunto tra due tratti di rampa; + = tratto a monte più
                                  # alto (gradino in discesa), - = più basso (gradino in salita)
    "posizione_giunto": 120.0,    # mm dall'ingresso della rampa (solo con gradino_giunto != 0)
    "passo_raccordo": 2.0,        # discretizzazione del raccordo: corde <= questo valore in gradi
                                  # e in mm (solo per controlli di sensibilità)
}
STAMPA = dict(STAMPA_DEFAULT)
SOVRAPPOSIZIONE_RACCORDO = 0.2  # mm: ogni corda entra nella vicina (resta sotto la superficie)
BASI = ("feltro", "plastica")   # stato della base nel modello dei materiali

# ---------------------------------------------------------------- pezzi
# Sagome dei sei pezzi del set dell'utente (set-utente-01, dati/misure_pezzi_torneo.csv):
# altezza e base sono STIME DA FOTO (±1,5-3 mm); le quote verticali dei singoli tratti e
# le larghezze non fotografate sono una ripartizione plausibile di un set Staunton
# (IPOTESI da verificare sul pezzo). Terna del pezzo: z = asse, origine al centro della base.
# Ogni parte: ("cil", nome, raggio, z0, z1) · ("sfera", nome, raggio, z_centro)
#             ("box", nome, (cx, cy, cz), (mezza_x, mezza_y, mezza_z))

# Pedone: H 48,5 · base 27 · collo 9 · collare 16 · testa 15 (stima da foto ±1,5).
PROFILO_PEDONE = [
    ("base",    13.5,  0.0,  6.0),
    ("piede",   10.5,  6.0, 11.0),
    ("fusto1",   8.0, 11.0, 18.0),
    ("fusto2",   5.5, 18.0, 26.0),
    ("collare",  8.0, 26.0, 29.0),
    ("collo",    4.5, 29.0, 34.0),
]
TESTA = (7.5, 41.0)     # sfera: raggio, quota del centro -> sommità 48,5

PEZZI = {
    "pedone": [("cil",) + t for t in PROFILO_PEDONE] + [("sfera", "testa") + TESTA],
    # Torre: H 50 · base 31,5 · collo 16 · bordo superiore 24 (stima da foto ±3).
    "torre": [
        ("cil", "base", 15.75, 0.0, 6.0), ("cil", "piede", 12.5, 6.0, 11.0),
        ("cil", "fusto", 10.5, 11.0, 26.0), ("cil", "collo", 8.0, 26.0, 36.0),
        ("cil", "testa", 12.0, 36.0, 50.0),
    ],
    # Cavallo: H 59 · base 33,5; la testa sporge ~30 mm in vista laterale, entro la base
    # (stima da foto ±3). Corpo e testa a parallelepipedi: è l'unico pezzo non simmetrico.
    "cavallo": [
        ("cil", "base", 16.75, 0.0, 6.0), ("cil", "piede", 13.5, 6.0, 12.0),
        ("box", "corpo", (-2.0, 0.0, 24.0), (11.0, 7.0, 12.0)),
        ("box", "collo", (0.0, 0.0, 40.5), (10.0, 7.5, 4.5)),
        ("box", "testa", (5.0, 0.0, 52.0), (14.0, 6.5, 7.0)),
    ],
    # Alfiere: H 70 · base 31 · collo 11,5 · collare 25 · mitra 20 (stima da foto ±3).
    "alfiere": [
        ("cil", "base", 15.5, 0.0, 6.0), ("cil", "piede", 12.0, 6.0, 12.0),
        ("cil", "fusto1", 9.0, 12.0, 26.0), ("cil", "fusto2", 6.5, 26.0, 40.0),
        ("cil", "collo", 5.75, 40.0, 44.0), ("cil", "collare", 12.5, 44.0, 47.0),
        ("sfera", "mitra", 10.0, 57.0), ("sfera", "pomolo", 2.5, 67.5),
    ],
    # Regina: H 81 · base 34 (stima da foto ±2); resto ipotizzato.
    "regina": [
        ("cil", "base", 17.0, 0.0, 7.0), ("cil", "piede", 13.5, 7.0, 13.0),
        ("cil", "fusto1", 10.0, 13.0, 30.0), ("cil", "fusto2", 7.0, 30.0, 50.0),
        ("cil", "collo", 6.0, 50.0, 56.0), ("cil", "collare", 13.0, 56.0, 60.0),
        ("cil", "corona", 10.0, 60.0, 74.0), ("sfera", "pomolo", 4.0, 77.0),
    ],
    # Re: H 95 · base 36 (stima da foto ±2); resto ipotizzato.
    "re": [
        ("cil", "base", 18.0, 0.0, 7.0), ("cil", "piede", 14.0, 7.0, 14.0),
        ("cil", "fusto1", 10.5, 14.0, 34.0), ("cil", "fusto2", 7.5, 34.0, 56.0),
        ("cil", "collo", 6.5, 56.0, 62.0), ("cil", "collare", 13.5, 62.0, 66.0),
        ("cil", "corona", 11.0, 66.0, 82.0), ("box", "croce", (0.0, 0.0, 88.5), (4.0, 1.5, 6.5)),
    ],
}
ORDINE_PEZZI = ["pedone", "torre", "cavallo", "alfiere", "regina", "re"]

# Piombo nella cavità della base: (raggio, altezza) in mm. IPOTESI: dimensioni tipiche
# di un set in plastica zavorrato, non misurate. Il cilindro parte a 1 mm dal fondo.
PIOMBO = {
    "pedone": (7.5, 6.0), "torre": (8.5, 7.0), "cavallo": (9.0, 7.0),
    "alfiere": (8.5, 7.0), "regina": (9.0, 8.0), "re": (10.0, 9.0),
}
DENSITA_PLASTICA = 1050.0   # kg/m³ (polistirene/ABS)
FATTORE_GUSCIO = 0.4        # pezzo cavo: frazione «piena» del volume esterno (IPOTESI)
DENSITA_PIOMBO = 11340.0

# Distribuzione delle masse (peso e baricentro NON misurati). Vedi la memoria di progetto:
# solo pezzi con guscio di plastica cavo; di norma c'è il piombo, ma esistono «spiombati».
MASSE = {
    "piombato": {"densita": DENSITA_PLASTICA * FATTORE_GUSCIO, "piombo": True},
    "spiombato": {"densita": DENSITA_PLASTICA * FATTORE_GUSCIO, "piombo": False},
}


def ingombro(pezzo):
    """(altezza, mezza larghezza massima attorno all'asse) del pezzo, in mm."""
    h, r = 0.0, 0.0
    for parte in PEZZI[pezzo]:
        if parte[0] == "cil":
            h, r = max(h, parte[4]), max(r, parte[2])
        elif parte[0] == "sfera":
            h, r = max(h, parte[3] + parte[2]), max(r, parte[2])
        else:
            (cx, cy, cz), (hx, hy, hz) = parte[2], parte[3]
            h = max(h, cz + hz)
            r = max(r, abs(cx) + hx, abs(cy) + hy)
    return h, r


def diametro_base(pezzo):
    return 2 * PEZZI[pezzo][0][2]


def geoms_pezzo(pezzo, massa, attrito, base="uniforme"):
    """Geom MJCF del pezzo (terna del pezzo: z = asse, origine al centro della base).

    base "uniforme" (modello del cartone, come nelle campagne precedenti): `attrito` è un
    numero, uguale per tutte le superfici di pezzo e guida.
    base "feltro" o "plastica" (modello dei materiali, guida in PLA): `attrito` è la coppia
    (feltro–PLA, plastica–PLA). Il primo STAMPA["spessore_feltro"] mm della base è un disco
    a parte: ha l'attrito del feltro se c'è, quello della plastica se il feltro manca
    (stessa geometria: confronto appaiato); il resto del pezzo ha l'attrito della plastica.
    I geom del pezzo hanno priority 1: in MuJoCo il contatto prende allora i parametri del
    geom con priority più alta (altrimenti l'attrito sarebbe il massimo dei due)."""
    m = MASSE[massa]
    if base == "uniforme":
        mu_corpo = mu_fondo = attrito
        prio = ""
    elif base in BASI:
        mu_f, mu_p = attrito
        mu_corpo, mu_fondo = mu_p, (mu_f if base == "feltro" else mu_p)
        prio = ' priority="1"'
    else:
        raise ValueError("base sconosciuta: %s (valide: uniforme, %s)" % (base, ", ".join(BASI)))
    stile = lambda mu, rgba="0.15 0.15 0.15 1": ('density="%g" friction="%g 0.005 0.0001"%s rgba="%s"'
                                                 % (m["densita"], mu, prio, rgba))
    att = stile(mu_corpo)
    out = []
    for i, parte in enumerate(PEZZI[pezzo]):
        tipo, nome = parte[0], "p_" + parte[1]
        if tipo == "cil":
            r, z0, z1 = parte[2:]
            if i == 0 and base != "uniforme":
                sf = float(STAMPA["spessore_feltro"])
                if not 0 < sf < z1 - z0:
                    raise ValueError("stampa.spessore_feltro deve stare tra 0 e %g mm" % (z1 - z0))
                colore = "0.15 0.45 0.20 1" if base == "feltro" else "0.35 0.35 0.35 1"
                out.append('<geom name="p_feltro" type="cylinder" size="%g %g" pos="0 0 %g" %s/>'
                           % (r * MM, sf / 2 * MM, (z0 + sf / 2) * MM, stile(mu_fondo, colore)))
                z0 += sf
            out.append('<geom name="%s" type="cylinder" size="%g %g" pos="0 0 %g" %s/>'
                       % (nome, r * MM, (z1 - z0) / 2 * MM, (z0 + z1) / 2 * MM, att))
        elif tipo == "sfera":
            r, zc = parte[2:]
            out.append('<geom name="%s" type="sphere" size="%g" pos="0 0 %g" %s/>'
                       % (nome, r * MM, zc * MM, att))
        else:
            c, h = parte[2], parte[3]
            out.append('<geom name="%s" type="box" size="%g %g %g" pos="%g %g %g" %s/>'
                       % ((nome,) + tuple(v * MM for v in h) + tuple(v * MM for v in c) + (att,)))
    if m["piombo"]:
        rz, hz = PIOMBO[pezzo]
        # solo massa: non partecipa ai contatti
        out.append('<geom name="p_piombo" type="cylinder" size="%g %g" pos="0 0 %g" density="%g" '
                   'contype="0" conaffinity="0" rgba="0.5 0.5 0.55 1"/>'
                   % (rz * MM, hz / 2 * MM, (1.0 + hz / 2) * MM, DENSITA_PIOMBO))
    return out


def applica_override(override, cfg=None):
    """Sovrascrive (in memoria, solo in questo processo) valori di CONFIG con quelli di
    `override` (dizionario annidato). genera_svg.py NON viene modificato.
    La chiave "stampa" (che CONFIG non ha) va in STAMPA. Chiavi sconosciute = errore."""
    if cfg is None:
        override = dict(override or {})
        stampa = override.pop("stampa", None)
        if stampa is not None:
            if not isinstance(stampa, dict):
                raise TypeError('override: "stampa" deve essere un oggetto JSON')
            for k, v in stampa.items():
                if k not in STAMPA_DEFAULT:
                    raise KeyError("override: chiave sconosciuta in stampa: %s (valide: %s)"
                                   % (k, ", ".join(STAMPA_DEFAULT)))
                rif = STAMPA_DEFAULT[k]
                if isinstance(rif, bool) != isinstance(v, bool) or not isinstance(v, (int, float)):
                    raise TypeError("override: stampa.%s deve essere %s"
                                    % (k, "true o false" if isinstance(rif, bool) else "un numero"))
                STAMPA[k] = v
        cfg = CONFIG
    for k, v in (override or {}).items():
        if k not in cfg:
            raise KeyError("override: chiave sconosciuta in CONFIG: %s" % k)
        if isinstance(v, dict):
            applica_override(v, cfg[k])
        else:
            cfg[k] = v


# ---------------------------------------------------------------- guida (statica)
def _box(nome, codice, terna, centro, mezze, rot_y=0.0):
    return {"nome": nome, "codice": codice, "terna": terna,
            "centro": tuple(centro), "mezze": tuple(mezze), "rot_y": rot_y}


def raccordo(inclinazione):
    """Raccordo rampa -> uscita per una rampa inclinata di `inclinazione` gradi.

    Restituisce (R, delta, T): raggio (mm), angolo fra i piani di rampa e uscita (gradi) e
    distanza dei due punti di tangenza dal vertice (mm; 0 con lo spigolo vivo).
    T = R·tan(delta/2). La rampa (piano B1) finisce a T prima del vertice, il piano C1
    comincia a T dopo; la zona d'uscita del pezzo comincia dopo il raccordo (x_uscita > T)."""
    R = float(STAMPA["raggio_raccordo"])
    phi = float(STAMPA["pendenza_uscita"])
    delta = inclinazione - phi
    if R < 0:
        raise ValueError("stampa.raggio_raccordo deve essere >= 0")
    if delta <= 0:
        raise ValueError("stampa.pendenza_uscita (%g°) deve essere minore dell'inclinazione "
                         "della rampa (%g°)" % (phi, inclinazione))
    T = R * math.tan(math.radians(delta) / 2) if R > 0 else 0.0
    return R, delta, T


def arco_raccordo(inclinazione):
    """Centro dell'arco e vertici della spezzata (corde) del raccordo, in mm, terna mondo
    (sezione x-z): dal punto di tangenza sulla rampa a quello sull'uscita. I vertici
    stanno sull'arco; passo <= STAMPA["passo_raccordo"] in gradi e in mm."""
    R, delta, T = raccordo(inclinazione)
    a = math.radians(inclinazione)
    cx = -T * math.cos(a) + R * math.sin(a)     # centro = tangenza su rampa + R·normale
    cz = T * math.sin(a) + R * math.cos(a)
    passo = float(STAMPA["passo_raccordo"])
    if passo <= 0:
        raise ValueError("stampa.passo_raccordo deve essere > 0")
    n = max(1, int(math.ceil(delta / passo - 1e-9)),
            int(math.ceil(R * math.radians(delta) / passo - 1e-9)))
    vertici = []
    for k in range(n + 1):
        ak = math.radians(inclinazione - delta * k / n)    # pendenza locale della superficie
        vertici.append((cx - R * math.sin(ak), cz - R * math.cos(ak)))
    return (cx, cz), vertici


def _raccordo_guida(p, cw, t, Wc, hc2):
    """Parallelepipedi del raccordo (terna mondo, rot_y = pendenza della corda in gradi):
    per ogni corda un fondo largo quanto C1 e due guide del canale alte quanto C2, con le
    facce interne a ±canale/2 come B3 e C2 (guide laterali continue lungo il raccordo)."""
    if raccordo(p["inclinazione"])[0] <= 0:
        return []
    _, V = arco_raccordo(p["inclinazione"])
    ov = SOVRAPPOSIZIONE_RACCORDO
    out = []
    for k in range(len(V) - 1):
        (x0, z0), (x1, z1) = V[k], V[k + 1]
        ell = math.hypot(x1 - x0, z1 - z0)
        beta = math.atan2(z0 - z1, x1 - x0)           # pendenza della corda verso valle (rad)
        nx, nz = math.sin(beta), math.cos(beta)       # normale verso l'alto
        mx, mz = (x0 + x1) / 2, (z0 + z1) / 2
        out.append(_box("raccordo_%02d" % k, "raccordo", "mondo",
                        (mx - nx * t / 2, 0, mz - nz * t / 2), (ell / 2 + ov, Wc / 2, t / 2),
                        rot_y=math.degrees(beta)))
        for s in (-1, 1):
            out.append(_box("guida_raccordo_%+d_%02d" % (s, k), "C2", "mondo",
                            (mx + nx * hc2 / 2, s * (cw / 2 + t / 2), mz + nz * hc2 / 2),
                            (ell / 2 + ov, t / 2, hc2 / 2), rot_y=math.degrees(beta)))
    return out


def geometria_guida(p):
    """Elenco di parallelepipedi (mm) della guida (moduli B e C), dai valori di CONFIG e STAMPA.

    p: parametri della variante (inclinazione, canale, soglia_h, b5 ...).
    Le posizioni lungo la rampa seguono le linee di registro disegnate su B1 (ramp_floor):
    guide B3 da 8 a L-30, combi B4 da 10 a 150, soglia a L-22 (distanze dall'ingresso).
    Con i default di STAMPA è la guida in cartone delle campagne precedenti.
    """
    r = CONFIG["rampa"]
    L, W = r["lunghezza"], r["larghezza"]
    c4 = CONFIG["combo_B4"]
    uc = CONFIG["uscita_C"]
    t = float(STAMPA["spessore_parete"])
    if t <= 0:
        raise ValueError("stampa.spessore_parete deve essere > 0")
    cw = p["canale"]
    _, _, T = raccordo(p["inclinazione"])
    terna_u = "uscita" if STAMPA["pendenza_uscita"] else "mondo"
    x = lambda d: d - L        # distanza dall'ingresso -> x nella terna rampa
    B = []

    # B1 piano rampa: dall'ingresso al punto di tangenza del raccordo (con lo spigolo vivo,
    # T = 0: fino al vertice). Con gradino_giunto, due tratti: quello a monte rialzato.
    hg, dg = float(STAMPA["gradino_giunto"]), float(STAMPA["posizione_giunto"])
    if hg:
        if not 0 < dg < L - T:
            raise ValueError("stampa.posizione_giunto deve stare tra 0 e %g mm dall'ingresso" % (L - T))
        B.append(_box("piano_monte", "B1", "rampa", (x(dg / 2), 0, hg - t / 2), (dg / 2, W / 2, t / 2)))
        B.append(_box("piano", "B1", "rampa", ((x(dg) - T) / 2, 0, -t / 2), ((L - dg - T) / 2, W / 2, t / 2)))
    else:
        B.append(_box("piano", "B1", "rampa", ((-L - T) / 2, 0, -t / 2), ((L - T) / 2, W / 2, t / 2)))
    # B2 pareti laterali (linea di registro a 4 mm dal bordo, parete verso l'interno): la faccia
    # interna resta quella della sagoma in cartone, lo spessore cresce verso l'esterno
    for s in (-1, 1):
        B.append(_box("parete_%+d" % s, "B2", "rampa",
                      (-L / 2, s * (W / 2 - 4 - SPESSORE_CARTONE + t / 2), r["parete_altezza"] / 2),
                      (L / 2, t / 2, r["parete_altezza"] / 2)))
    # B3 guide del canale (faccia interna a ±canale/2); con guide_continue fino al raccordo
    hb3 = r["guida_base_altezza"]
    d0, d1 = 8.0, (L - T if STAMPA["guide_continue"] else L - 30.0)
    for s in (-1, 1):
        B.append(_box("guida_%+d" % s, "B3", "rampa",
                      ((x(d0) + x(d1)) / 2, s * (cw / 2 + t / 2), hb3 / 2),
                      ((d1 - d0) / 2, t / 2, hb3 / 2)))
    # B4 combi: trapezio approssimato a gradini da 10 mm
    dc = r["combi_distanza_da_asse"]
    c0, c1 = 10.0, 10.0 + c4["lunghezza"]
    he, hx = c4["altezza_ingresso"], c4["altezza_uscita"]
    h_b4 = lambda d: he + (hx - he) * (d - c0) / (c1 - c0)
    passo = 10.0
    n = int(round((c1 - c0) / passo))
    for s in (-1, 1):
        for i in range(n):
            dm = c0 + (i + 0.5) * passo
            h = h_b4(dm)
            B.append(_box("combo_%+d_%02d" % (s, i), "B4", "rampa",
                          (x(dm), s * (dc + t / 2), h / 2), (passo / 2, t / 2, h / 2)))
    # B5 striscia curva: lastra inclinata appoggiata sui combi (la freccia dell'arco
    # è ignorata: prudenziale di qualche mm)
    if p.get("b5", True):
        ts = 0.5
        dx, dz = (c1 - c0), (hx - he)
        a = math.atan2(-dz, dx)                       # pendenza verso valle (rad)
        lung = math.hypot(dx, dz)
        cx, cz = (x(c0) + x(c1)) / 2, (he + hx) / 2
        cx += math.sin(a) * ts / 2
        cz += math.cos(a) * ts / 2
        B.append(_box("striscia", "B5", "rampa", (cx, 0, cz),
                      (lung / 2, dc + t, ts / 2), rot_y=math.degrees(a)))
    # soglia removibile: strisciolina di cartone sulla linea a L-22
    hs = p.get("soglia_h", t)
    if hs > 0:
        if T > 22.0 - 4.0:
            raise ValueError("soglia (a L-22) sopra il raccordo: con soglia serve T <= 18 mm")
        B.append(_box("soglia", "soglia", "rampa", (x(L - 22.0), 0, hs / 2),
                      (4.0, W / 2 - 10, hs / 2)))

    # modulo C: piano d'uscita dal punto di tangenza (T dal vertice) al fermo; orizzontale
    # (terna mondo) o in pendenza (terna uscita)
    Lc, Wc = uc["lunghezza"], uc["larghezza"]
    if Lc <= T:
        raise ValueError("uscita_C.lunghezza (%g) deve superare il raccordo (T = %.1f mm)" % (Lc, T))
    B.append(_box("piano_uscita", "C1", terna_u, ((T + Lc) / 2, 0, -t / 2), ((Lc - T) / 2, Wc / 2, t / 2)))
    hc2 = uc["guida_altezza"]
    for s in (-1, 1):
        B.append(_box("guida_uscita_%+d" % s, "C2", terna_u,
                      ((T + Lc) / 2, s * (cw / 2 + t / 2), hc2 / 2), ((Lc - T) / 2, t / 2, hc2 / 2)))
    # fermo in fondo all'uscita (nella prova reale: la mano o un blocchetto), a Lc dal vertice
    B.append(_box("fermo", "fermo", terna_u, (Lc + t / 2, 0, 15), (t / 2, Wc / 2, 15)))
    # raccordo rampa -> uscita (nessun parallelepipedo con lo spigolo vivo)
    B += _raccordo_guida(p, cw, t, Wc, hc2)
    return B


def _rot_y(gradi):
    """Matrice 3×3 (lista di righe) di rotazione attorno a y (come euler="0 gradi 0")."""
    a = math.radians(gradi)
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def _in_mondo(terna, inclinazione, v):
    """Vettore (x, y, z) dalla terna `terna` alla terna mondo."""
    if terna == "mondo":
        return tuple(v)
    R = _rot_y(inclinazione if terna == "rampa" else STAMPA["pendenza_uscita"])
    return tuple(sum(R[i][j] * v[j] for j in range(3)) for i in range(3))


def verifica_raccordo(p, campioni=4000):
    """Controllo numerico del raccordo, sezione a y = 0 (mm). Confronta la superficie su cui
    corre il pezzo (inviluppo superiore delle facce dei parallelepipedi B1, raccordo e C1) con
    il profilo ideale rampa + arco + uscita, da 10 mm prima a 10 mm dopo i punti di tangenza:
    scostamento massimo (gradini, fessure, corde) e tratti scoperti. Controlla anche che le
    guide del canale coprano tutto il raccordo con la faccia interna a ±canale/2.
    Restituisce un dizionario; None con lo spigolo vivo."""
    th = p["inclinazione"]
    R, delta, T = raccordo(th)
    if R <= 0:
        return None
    phi = float(STAMPA["pendenza_uscita"])
    (cx, cz), V = arco_raccordo(th)
    ta, tp = math.tan(math.radians(th)), math.tan(math.radians(phi))
    xr, xu = V[0][0], V[-1][0]

    def ideale(xx):
        if xx <= xr:
            return -xx * ta
        if xx >= xu:
            return -xx * tp
        return cz - math.sqrt(max(0.0, R * R - (xx - cx) ** 2))

    facce, guide = [], []
    cw = p["canale"]
    for b in geometria_guida(p):
        Rb = _rot_y(b["rot_y"])
        hx, hy, hz = b["mezze"]
        loc = lambda v: tuple(b["centro"][i] + sum(Rb[i][j] * v[j] for j in range(3)) for i in range(3))
        if b["codice"] in ("B1", "raccordo", "C1"):
            a = _in_mondo(b["terna"], th, loc((-hx, 0, hz)))
            z = _in_mondo(b["terna"], th, loc((hx, 0, hz)))
            facce.append((a[0], a[2], z[0], z[2]))
        elif b["codice"] in ("B3", "C2") and b["centro"][1] > 0:
            a = _in_mondo(b["terna"], th, loc((-hx, -hy, -hz)))
            z = _in_mondo(b["terna"], th, loc((hx, -hy, -hz)))
            guide.append((min(a[0], z[0]), max(a[0], z[0]), a[1], z[1]))
    def tratto_scoperto(xa, xb, coperto):
        """Lunghezza (mm) del più lungo tratto di [xa, xb] in cui coperto(x) è falso."""
        passo, run, peggio = (xb - xa) / campioni, 0.0, 0.0
        for i in range(campioni + 1):
            run = 0.0 if coperto(xa + passo * i) else run + passo
            peggio = max(peggio, run)
        return peggio

    scost = 0.0
    x0, x1 = xr - 10.0, xu + 10.0
    for i in range(campioni + 1):
        xx = x0 + (x1 - x0) * i / campioni
        zs = [za + (zb - za) * (xx - xa) / (xb - xa) for xa, za, xb, zb in facce
              if min(xa, xb) - 1e-9 <= xx <= max(xa, xb) + 1e-9 and xb != xa]
        if zs:
            scost = max(scost, abs(max(zs) - ideale(xx)))
    scoperto = tratto_scoperto(x0, x1, lambda xx: any(
        min(xa, xb) - 1e-9 <= xx <= max(xa, xb) + 1e-9 for xa, _, xb, _ in facce))
    # guide: copertura in x della faccia interna (a filo del fondo) lungo il raccordo
    buchi = tratto_scoperto(xr, xu, lambda xx: any(ga - 1e-9 <= xx <= gb + 1e-9 for ga, gb, _, _ in guide))
    faccia_interna = max(abs(min(ya, yb) - cw / 2) for _, _, ya, yb in guide)
    return {"R": R, "T": T, "corde": len(V) - 1, "scostamento_mm": scost,
            "fondo_scoperto_mm": scoperto, "guide_scoperte_mm": buchi,
            "faccia_interna_guide_mm": faccia_interna}


# ---------------------------------------------------------------- MJCF
def mjcf(p, pezzo, massa, attrito, base="uniforme"):
    """Documento MJCF completo per una variante.

    attrito: numero con base "uniforme" (stesso attrito per pezzo e guida, modello del
    cartone); coppia (feltro–PLA, plastica–PLA) con base "feltro" o "plastica" (modello dei
    materiali: nei contatti vale l'attrito del pezzo, vedi geoms_pezzo)."""
    mu_guida = attrito if base == "uniforme" else attrito[1]   # con priority non conta
    terne = {"rampa": [], "mondo": [], "uscita": []}
    for b in geometria_guida(p):
        cx, cy, cz = (v * MM for v in b["centro"])
        hx, hy, hz = (v * MM for v in b["mezze"])
        rgba = {"B1": "0.80 0.66 0.45 1", "B2": "0.72 0.58 0.40 0.35", "B3": "0.55 0.42 0.28 1",
                "B4": "0.72 0.58 0.40 0.35", "B5": "0.30 0.50 0.85 0.55", "soglia": "0.85 0.25 0.20 1",
                "C1": "0.80 0.66 0.45 1", "C2": "0.55 0.42 0.28 1", "fermo": "0.5 0.5 0.5 0.4",
                "raccordo": "0.90 0.55 0.30 1"}[b["codice"]]
        s = ('<geom name="%s" type="box" pos="%g %g %g" size="%g %g %g" euler="0 %g 0" '
             'friction="%g 0.005 0.0001" rgba="%s"/>'
             % (b["nome"], cx, cy, cz, hx, hy, hz, b["rot_y"], mu_guida, rgba))
        terne[b["terna"]].append(s)
    corpo_uscita = ""
    if terne["uscita"]:
        corpo_uscita = ('\n    <body name="uscita" euler="0 %g 0">\n      %s\n    </body>'
                        % (STAMPA["pendenza_uscita"], "\n      ".join(terne["uscita"])))
    smorz = float(STAMPA["smorzamento_contatto"])
    if not 0.5 <= smorz <= 2.0:
        raise ValueError("stampa.smorzamento_contatto deve stare tra 0,5 e 2 (sotto 0,5 il "
                         "contatto di MuJoCo restituisce più energia di quella ricevuta: rimbalzo irreale)")
    return """<mujoco model="guida">
  <compiler angle="degree"/>
  <option timestep="0.0005" gravity="0 0 -9.81" cone="elliptic" impratio="5" noslip_iterations="20">
    <flag multiccd="enable"/>
  </option>
  <default><geom condim="3" solref="0.004 %g" solimp="0.95 0.99 0.0005"/></default>
  <worldbody>
    <light pos="0 0 1" dir="0 0 -1"/>
    %s
    <body name="rampa" euler="0 %g 0">
      %s
    </body>%s
    <body name="pezzo">
      <freejoint name="libero"/>
      %s
    </body>
  </worldbody>
</mujoco>
""" % (smorz, "\n    ".join(terne["mondo"]), p["inclinazione"], "\n      ".join(terne["rampa"]),
       corpo_uscita, "\n      ".join(geoms_pezzo(pezzo, massa, attrito, base)))


def rot_rampa(inclinazione):
    """Matrice 3×3 (lista di righe) terna rampa -> mondo (rotazione attorno a y)."""
    a = math.radians(inclinazione)
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
