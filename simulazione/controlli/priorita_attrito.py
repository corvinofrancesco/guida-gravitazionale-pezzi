#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Controllo riproducibile (MuJoCo 3.3.0): quale coefficiente d'attrito vale in un contatto tra
pezzo e guida? Un cubo su un piano a 20°, con e senza priority="1" sui geom del cubo.
A pari priorità MuJoCo prende il MASSIMO dei due attriti; con priority sul cubo vale quello
del cubo (è ciò che usa modello.py: nei contatti vale il coefficiente del pezzo).

Uso:  simulazione/.venv/bin/python simulazione/controlli/priorita_attrito.py
Atteso: con priority=1 il cubo (μ 0,2) scivola anche su un piano con μ 1,0 (≈ 0,9 m in 1 s);
senza priority resta fermo; il cubo con μ 1,0 su piano con μ 0,2 resta fermo in entrambi i casi.
Conta il confronto tra i casi, non il valore assoluto: in questo banco semplificato (cono ellittico)
lo spostamento del caso di controllo (0,2 su 0,2) è circa 0,89 m, un po' sopra g(sin θ − μ cos θ)/2 = 0,76 m.
"""
import math

import mujoco
import numpy as np


def prova(mu_pezzo, mu_piano, priorita, gradi=20):
    a = math.radians(gradi)
    pos = np.array([0.1 * math.cos(a), 0, -0.1 * math.sin(a)]) + 0.0102 * np.array([math.sin(a), 0, math.cos(a)])
    xml = f'''<mujoco><option timestep="0.0005" cone="elliptic" impratio="5" noslip_iterations="20"/>
<default><geom condim="3" solref="0.004 1" solimp="0.95 0.99 0.0005"/></default>
<worldbody><body euler="0 {gradi} 0"><geom type="box" size="0.5 0.2 0.005" pos="0 0 -0.005" friction="{mu_piano} 0.005 0.0001"/></body>
<body pos="{pos[0]} 0 {pos[2]}" euler="0 {gradi} 0"><freejoint/>
<geom type="box" size="0.01 0.01 0.01" density="500" friction="{mu_pezzo} 0.005 0.0001" {'priority="1"' if priorita else ''}/></body></worldbody></mujoco>'''
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    p0 = d.qpos[:3].copy()
    for _ in range(2000):
        mujoco.mj_step(m, d)
    return float(np.linalg.norm(d.qpos[:3] - p0))


if __name__ == "__main__":
    for mp, mq in [(0.2, 1.0), (1.0, 0.2), (0.2, 0.2)]:
        for pr in (0, 1):
            print("pezzo %.1f · piano %.1f · priority pezzo %d · spostamento in 1 s: %.4f m" % (mp, mq, pr, prova(mp, mq, pr)))
