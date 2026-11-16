#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crea risultati/visualizzatore.html: rigioca in 3D i lanci campione salvati da simula.py.

Uso (dopo aver eseguito le simulazioni):
    simulazione/.venv/bin/python simulazione/simula.py
    simulazione/.venv/bin/python simulazione/simula.py --senza-b5 --soglia 0 --uscita simulazione/risultati/senza_b5
    simulazione/.venv/bin/python simulazione/visualizza.py
Solo libreria standard.
"""

import json
import os

QUI = os.path.dirname(os.path.abspath(__file__))
RIS = os.path.join(QUI, "risultati")

SCENARI = [
    ("attuale", "Guida attuale (B5 + soglia 3 mm)", os.path.join(RIS, "traiettorie.json")),
    ("senza_b5", "Senza B5 e senza soglia (controprova)", os.path.join(RIS, "senza_b5", "traiettorie.json")),
]


def main():
    dati = {"scenari": []}
    for chiave, nome, f in SCENARI:
        if not os.path.exists(f):
            print("manca %s: salto lo scenario" % f)
            continue
        with open(f, encoding="utf-8") as fh:
            t = json.load(fh)
        dati["fps"] = t["fps"]
        dati["pedone"] = t["pedone"]
        dati["scenari"].append({"chiave": chiave, "nome": nome,
                                "geometria": t["geometria"], "lanci": t["lanci"]})
    with open(os.path.join(QUI, "visualizzatore_modello.html"), encoding="utf-8") as fh:
        html = fh.read()
    html = html.replace("/*DATI*/null", json.dumps(dati, separators=(",", ":")))
    out = os.path.join(RIS, "visualizzatore.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("scritto", out, "(%d kB)" % (len(html) // 1024))


if __name__ == "__main__":
    main()
