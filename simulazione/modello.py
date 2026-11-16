#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modello 3D (MuJoCo) della guida: geometria letta da CONFIG di genera_svg.py,
pedone ricostruito dalle misure in dati/misure_pezzi_torneo.csv.

Convenzioni:
- tutte le misure interne sono in mm; nel file MJCF si convertono in metri;
- terna «rampa»: origine al bordo di USCITA della rampa, sul piano; x verso valle
  (l'ingresso sta a x = -lunghezza), y trasversale, z normale al piano;
- terna «mondo»: origine coincidente, piano di uscita C orizzontale a z = 0, x verso valle.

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
SPESSORE = 3.0          # cartone ondulato a onda singola (inventario)

# ---------------------------------------------------------------- pedone
# Profilo del pedone del set dell'utente (set-utente-01, stimato da foto ±1,5 mm):
# altezza 48,5 · base 27 · collo 9 · collare 16 · testa 15.
# Le quote verticali dei singoli tratti NON sono misurate: sono una ripartizione
# plausibile di un pedone Staunton (da verificare sul pezzo).
# Ogni tratto: (nome, raggio, z_inizio, z_fine) in mm, z dal piano d'appoggio.
PROFILO_PEDONE = [
    ("base",    13.5,  0.0,  6.0),
    ("piede",   10.5,  6.0, 11.0),
    ("fusto1",   8.0, 11.0, 18.0),
    ("fusto2",   5.5, 18.0, 26.0),
    ("collare",  8.0, 26.0, 29.0),
    ("collo",    4.5, 29.0, 34.0),
]
TESTA = (7.5, 41.0)     # sfera: raggio, quota del centro -> sommità 48,5

# Distribuzione delle masse (peso e baricentro NON misurati: due ipotesi estreme).
MASSE = {
    # legno di bosso/acero, nessuna zavorra
    "legno": {"densita": 800.0, "zavorra": None},
    # stesso legno + zavorra di piombo nella base (cilindro r9 × 5 mm ≈ 14 g)
    "zavorrato": {"densita": 800.0, "zavorra": (9.0, 0.5, 5.5, 11300.0)},
}


def geoms_pedone(massa, attrito):
    """Geom MJCF del pedone (terna del pezzo: z = asse, origine al centro della base)."""
    m = MASSE[massa]
    out = []
    for nome, r, z0, z1 in PROFILO_PEDONE:
        out.append('<geom name="p_%s" type="cylinder" size="%g %g" pos="0 0 %g" density="%g" '
                   'friction="%g 0.005 0.0001" rgba="0.15 0.15 0.15 1"/>'
                   % (nome, r * MM, (z1 - z0) / 2 * MM, (z0 + z1) / 2 * MM, m["densita"], attrito))
    r, zc = TESTA
    out.append('<geom name="p_testa" type="sphere" size="%g" pos="0 0 %g" density="%g" '
               'friction="%g 0.005 0.0001" rgba="0.15 0.15 0.15 1"/>'
               % (r * MM, zc * MM, m["densita"], attrito))
    if m["zavorra"]:
        rz, z0, z1, dz = m["zavorra"]
        # solo massa: non partecipa ai contatti
        out.append('<geom name="p_zavorra" type="cylinder" size="%g %g" pos="0 0 %g" density="%g" '
                   'contype="0" conaffinity="0" rgba="0.5 0.5 0.55 1"/>'
                   % (rz * MM, (z1 - z0) / 2 * MM, (z0 + z1) / 2 * MM, dz))
    return out


# ---------------------------------------------------------------- guida (statica)
def _box(nome, codice, terna, centro, mezze, rot_y=0.0):
    return {"nome": nome, "codice": codice, "terna": terna,
            "centro": tuple(centro), "mezze": tuple(mezze), "rot_y": rot_y}


def geometria_guida(p):
    """Elenco di parallelepipedi (mm) della guida ATTUALE (moduli B e C), dai valori di CONFIG.

    p: parametri della variante (canale, soglia_h, b5 ...).
    Le posizioni lungo la rampa seguono le linee di registro disegnate su B1 (ramp_floor):
    guide B3 da 8 a L-30, combi B4 da 10 a 150, soglia a L-22 (distanze dall'ingresso).
    """
    r = CONFIG["rampa"]
    L, W = r["lunghezza"], r["larghezza"]
    c4 = CONFIG["combo_B4"]
    uc = CONFIG["uscita_C"]
    t = SPESSORE
    cw = p["canale"]
    x = lambda d: d - L        # distanza dall'ingresso -> x nella terna rampa
    B = []

    # B1 piano rampa
    B.append(_box("piano", "B1", "rampa", (-L / 2, 0, -t / 2), (L / 2, W / 2, t / 2)))
    # B2 pareti laterali (linea di registro a 4 mm dal bordo, parete verso l'interno)
    for s in (-1, 1):
        B.append(_box("parete_%+d" % s, "B2", "rampa",
                      (-L / 2, s * (W / 2 - 4 - t / 2), r["parete_altezza"] / 2),
                      (L / 2, t / 2, r["parete_altezza"] / 2)))
    # B3 guide del canale
    hb3 = r["guida_base_altezza"]
    d0, d1 = 8.0, L - 30.0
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
        B.append(_box("soglia", "soglia", "rampa", (x(L - 22.0), 0, hs / 2),
                      (4.0, W / 2 - 10, hs / 2)))

    # modulo C (orizzontale, a filo con l'uscita della rampa)
    Lc, Wc = uc["lunghezza"], uc["larghezza"]
    B.append(_box("piano_uscita", "C1", "mondo", (Lc / 2, 0, -t / 2), (Lc / 2, Wc / 2, t / 2)))
    hc2 = uc["guida_altezza"]
    for s in (-1, 1):
        B.append(_box("guida_uscita_%+d" % s, "C2", "mondo",
                      (Lc / 2, s * (cw / 2 + t / 2), hc2 / 2), (Lc / 2, t / 2, hc2 / 2)))
    # fermo in fondo all'uscita (nella prova reale: la mano o un blocchetto)
    B.append(_box("fermo", "fermo", "mondo", (Lc + t / 2, 0, 15), (t / 2, Wc / 2, 15)))
    return B


# ---------------------------------------------------------------- MJCF
def mjcf(p, massa, attrito):
    """Documento MJCF completo per una variante."""
    g = []
    rampa, mondo = [], []
    for b in geometria_guida(p):
        cx, cy, cz = (v * MM for v in b["centro"])
        hx, hy, hz = (v * MM for v in b["mezze"])
        rgba = {"B1": "0.80 0.66 0.45 1", "B2": "0.72 0.58 0.40 0.35", "B3": "0.55 0.42 0.28 1",
                "B4": "0.72 0.58 0.40 0.35", "B5": "0.30 0.50 0.85 0.55", "soglia": "0.85 0.25 0.20 1",
                "C1": "0.80 0.66 0.45 1", "C2": "0.55 0.42 0.28 1", "fermo": "0.5 0.5 0.5 0.4"}[b["codice"]]
        s = ('<geom name="%s" type="box" pos="%g %g %g" size="%g %g %g" euler="0 %g 0" '
             'friction="%g 0.005 0.0001" rgba="%s"/>'
             % (b["nome"], cx, cy, cz, hx, hy, hz, b["rot_y"], attrito, rgba))
        (rampa if b["terna"] == "rampa" else mondo).append(s)
    return """<mujoco model="guida">
  <compiler angle="degree"/>
  <option timestep="0.0005" gravity="0 0 -9.81" cone="elliptic" impratio="5" noslip_iterations="20">
    <flag multiccd="enable"/>
  </option>
  <default><geom condim="3" solref="0.004 1" solimp="0.95 0.99 0.0005"/></default>
  <worldbody>
    <light pos="0 0 1" dir="0 0 -1"/>
    %s
    <body name="rampa" euler="0 %g 0">
      %s
    </body>
    <body name="pedone">
      <freejoint name="libero"/>
      %s
    </body>
  </worldbody>
</mujoco>
""" % ("\n    ".join(mondo), p["inclinazione"], "\n      ".join(rampa),
       "\n      ".join(geoms_pedone(massa, attrito)))


def rot_rampa(inclinazione):
    """Matrice 3×3 (lista di righe) terna rampa -> mondo (rotazione attorno a y)."""
    a = math.radians(inclinazione)
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
