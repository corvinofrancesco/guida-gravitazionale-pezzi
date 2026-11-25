#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prova di riconoscimento per la stazione D (architettura B, vedi README del repo).

Serve a capire, PRIMA di stampare qualsiasi parte, se la sola sagoma (lunghezza, larghezza,
area) e la luminosità vista da una webcam bastano a distinguere i 6 tipi di pezzo e i due
colori. Si usa sul Raspberry Pi con la webcam USB.

Comandi (dalla cartella stazione/):
    python3 prova_riconoscimento.py anteprima                  # controlla l'inquadratura
    python3 prova_riconoscimento.py acquisisci --vista alto    # foto guidate, pezzi coricati
    python3 prova_riconoscimento.py acquisisci --vista lato    # foto guidate, pezzi in piedi
    python3 prova_riconoscimento.py analizza prove/<cartella>  # misure e riepilogo

Dipendenze sul Raspberry Pi OS:  sudo apt install -y python3-opencv
I risultati sono una prova di fattibilità, non una validazione della stazione.
"""

import argparse
import csv
import datetime
import json
import math
import os
import statistics
import subprocess
import sys
import time

try:
    import cv2
    import numpy as np
except ImportError:
    sys.exit("Manca OpenCV. Sul Raspberry Pi: sudo apt install -y python3-opencv")

PEZZI = ["re", "regina", "alfiere", "cavallo", "torre", "pedone"]
COLORI = ["bianco", "nero"]
MONETA_MM = 25.75          # diametro della moneta da 2 euro
POSE = {"alto": "coricato", "lato": "in_piedi"}
CONSIGLI = {
    "alto": ["al centro del riquadro, dritto", "ruotato di circa 45 gradi",
             "verso un angolo, con la testa dall'altra parte"],
    "lato": ["al centro, davanti alla webcam", "ruotato su se stesso di 90 gradi",
             "spostato di 3-4 cm a destra o a sinistra"],
}


# ---------------------------------------------------------------- webcam
def apri_camera(a):
    cam = cv2.VideoCapture(a.camera)
    if not cam.isOpened():
        sys.exit("Webcam non trovata (indice %d). Controlla con: ls /dev/video*" % a.camera)
    cam.set(cv2.CAP_PROP_FRAME_WIDTH, a.larghezza)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, a.altezza)
    cam.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    for _ in range(30):            # lascia assestare esposizione e bilanciamento del bianco
        cam.read()
    if not a.non_bloccare:
        blocca_automatismi(a.camera)
        for _ in range(10):
            cam.read()
    return cam


# Controlli UVC che cambiano l'immagine da sola (nomi nuovi e vecchi del kernel Linux).
BLOCCHI = {"auto_exposure": 1, "exposure_auto": 1, "white_balance_automatic": 0,
           "white_balance_temperature_auto": 0, "exposure_dynamic_framerate": 0,
           "exposure_auto_priority": 0, "backlight_compensation": 0}


def blocca_automatismi(indice):
    """Ferma esposizione e bilanciamento automatici ai valori appena assestati (solo Linux,
    serve v4l2-ctl). Le webcam con «correzione automatica della luce» altrimenti cambiano
    luminosità e colori quando entra un pezzo bianco o nero."""
    dev = "/dev/video%d" % indice
    try:
        elenco = subprocess.run(["v4l2-ctl", "-d", dev, "-l"], capture_output=True,
                                text=True, timeout=10).stdout
    except (OSError, subprocess.SubprocessError):
        print("v4l2-ctl non disponibile: automatismi della webcam non bloccati "
              "(sudo apt install -y v4l-utils).")
        return
    presenti = {riga.split()[0] for riga in elenco.splitlines() if riga.strip()}
    fatti = []
    for nome, valore in BLOCCHI.items():
        if nome in presenti:
            r = subprocess.run(["v4l2-ctl", "-d", dev, "-c", "%s=%d" % (nome, valore)],
                               capture_output=True, text=True)
            if r.returncode == 0:
                fatti.append(nome)
    print("Automatismi bloccati: %s" % (", ".join(fatti) or "nessuno (la webcam non li espone)"))


def scatta(cam, n=5):
    """Media di n fotogrammi recenti (meno rumore)."""
    for _ in range(4):             # svuota i fotogrammi vecchi nel buffer
        cam.read()
    somma, k = None, 0
    for _ in range(n):
        ok, f = cam.read()
        if ok:
            somma = f.astype(np.float32) if somma is None else somma + f
            k += 1
    if not k:
        sys.exit("La webcam non restituisce immagini.")
    return (somma / k).astype(np.uint8)


def nitidezza(img):
    """Varianza del laplaciano al centro dell'immagine: più alta = più nitida."""
    h, w = img.shape[:2]
    centro = cv2.cvtColor(img[h // 3: 2 * h // 3, w // 3: 2 * w // 3], cv2.COLOR_BGR2GRAY)
    return float(cv2.Laplacian(centro, cv2.CV_64F).var())


def griglia(img):
    h, w = img.shape[:2]
    for i in (1, 2):
        cv2.line(img, (w * i // 3, 0), (w * i // 3, h), (0, 255, 255), 1)
        cv2.line(img, (0, h * i // 3), (w, h * i // 3), (0, 255, 255), 1)
    return img


def anteprima(a):
    cam = apri_camera(a)
    if os.environ.get("DISPLAY"):
        print("Anteprima dal vivo: premi q nella finestra per chiudere.")
        while True:
            ok, f = cam.read()
            if not ok:
                break
            n = nitidezza(f)
            griglia(f)
            cv2.putText(f, "nitidezza al centro: %.0f" % n, (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            cv2.imshow("anteprima (q per uscire)", f)
            if cv2.waitKey(30) & 0xFF == ord("q"):
                break
        cv2.destroyAllWindows()
    else:
        f = scatta(cam)
        n = nitidezza(f)
        cv2.imwrite("anteprima.jpg", griglia(f))
        print("Nessuno schermo: ho salvato anteprima.jpg (%dx%d). Aprila per controllare "
              "l'inquadratura." % (f.shape[1], f.shape[0]))
        print("Nitidezza al centro: %.0f (più alto = più nitido). Con una moneta al centro, "
              "prova 2-3 distanze e tieni quella con il valore più alto." % n)
    cam.release()


# ---------------------------------------------------------------- acquisizione
def acquisisci(a):
    posa = POSE[a.vista]
    giorno = datetime.date.today().isoformat()
    cartella = os.path.join(a.cartella, "%s_%s" % (giorno, a.vista))
    os.makedirs(cartella, exist_ok=True)
    cam = apri_camera(a)

    input("\n[sfondo] Togli tutto dal riquadro (solo il foglio colorato) e premi Invio ")
    cv2.imwrite(os.path.join(cartella, "sfondo.png"), scatta(cam))
    input("[scala] Metti una moneta da 2 euro al centro del riquadro"
          + (" (appoggiata in piedi, rivolta alla webcam)" if a.vista == "lato" else "")
          + " e premi Invio ")
    cv2.imwrite(os.path.join(cartella, "moneta.png"), scatta(cam))
    input("Togli la moneta e premi Invio ")

    elenco = [(p, c, k) for k in range(1, a.ripetizioni + 1) for c in COLORI for p in PEZZI]
    print("\nOra %d foto: un pezzo alla volta, %s. Invio = scatta, r = rifai la "
          "precedente, s = salta, q = esci.\n" % (len(elenco), posa.replace("_", " ")))
    i = 0
    while i < len(elenco):
        p, c, k = elenco[i]
        consiglio = CONSIGLI[a.vista][(k - 1) % len(CONSIGLI[a.vista])]
        r = input("[%d/%d] %s %s, %s: %s " % (i + 1, len(elenco), p, c,
                                              posa.replace("_", " "), consiglio)).strip().lower()
        if r == "q":
            break
        if r == "r" and i > 0:
            i -= 1
            continue
        if r != "s":
            nome = "%s_%s_%s_%d.png" % (p, c, posa, k)
            cv2.imwrite(os.path.join(cartella, nome), scatta(cam))
        i += 1
    cam.release()
    with open(os.path.join(cartella, "info.json"), "w", encoding="utf-8") as f:
        json.dump({"vista": a.vista, "posa": posa, "camera": a.camera,
                   "risoluzione": [a.larghezza, a.altezza], "data": giorno}, f, indent=1)
    print("\nFoto salvate in %s. Ora: python3 prova_riconoscimento.py analizza %s"
          % (cartella, cartella))


# ---------------------------------------------------------------- analisi
def sagoma(img, sfondo, soglia):
    """Contorno e maschera dell'oggetto più grande che differisce dallo sfondo."""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    lab0 = cv2.cvtColor(sfondo, cv2.COLOR_BGR2LAB).astype(np.float32)
    # compensa un cambio di luce generale (correzione automatica della webcam): il pezzo
    # occupa una piccola parte dell'immagine, quindi la mediana misura lo scarto dello sfondo
    lab -= np.median((lab - lab0).reshape(-1, 3), axis=0)
    diff = np.sqrt(((lab - lab0) ** 2).sum(axis=2))
    m = (diff > soglia).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    contorni = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]
    if not contorni:
        return None, None
    c = max(contorni, key=cv2.contourArea)
    piena = np.zeros(m.shape, np.uint8)
    cv2.drawContours(piena, [c], -1, 255, cv2.FILLED)
    return c, piena


def scala_mm(cartella, sfondo, soglia):
    img = cv2.imread(os.path.join(cartella, "moneta.png"))
    if img is None:
        sys.exit("Manca moneta.png nella cartella.")
    c, _ = sagoma(img, sfondo, soglia)
    if c is None:
        sys.exit("Non trovo la moneta in moneta.png: prova un'altra --soglia.")
    if cv2.contourArea(c) < 50:
        sys.exit("La moneta risulta troppo piccola: controlla moneta.png.")
    (_, _), (w, h), _ = cv2.minAreaRect(c)
    diametro_px = max(w, h)       # anche vista di taglio, il lato lungo è il diametro
    return MONETA_MM / diametro_px


def misura(img, sfondo, soglia, mm):
    t0 = time.perf_counter()
    c, piena = sagoma(img, sfondo, soglia)
    if c is None:
        return None
    (cx, cy), (w, h), ang = cv2.minAreaRect(c)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    luce = float(np.median(lab[:, :, 0][piena > 0])) * 100.0 / 255.0
    ms = (time.perf_counter() - t0) * 1000.0
    return {"lunghezza_mm": max(w, h) * mm, "larghezza_mm": min(w, h) * mm,
            "area_mm2": cv2.contourArea(c) * mm * mm, "luminosita": luce,
            "tempo_ms": ms, "contorno": c, "rettangolo": ((cx, cy), (w, h), ang)}


def classifica_loo(righe, chiavi, etichetta):
    """Accuratezza 'lascia-uno-fuori' con il centroide più vicino (variabili standardizzate)."""
    if len({r[etichetta] for r in righe}) < 2 or len(righe) < 3:
        return None, []
    medie = {k: statistics.mean(r[k] for r in righe) for k in chiavi}
    dev = {k: (statistics.pstdev(r[k] for r in righe) or 1.0) for k in chiavi}
    z = lambda r: [(r[k] - medie[k]) / dev[k] for k in chiavi]
    giusti, errori = 0, []
    for i, r in enumerate(righe):
        gruppi = {}
        for j, s in enumerate(righe):
            if j != i:
                gruppi.setdefault(s[etichetta], []).append(z(s))
        cent = {g: [statistics.mean(v[d] for v in vs) for d in range(len(chiavi))]
                for g, vs in gruppi.items()}
        x = z(r)
        stima = min(cent, key=lambda g: math.dist(x, cent[g]))
        if stima == r[etichetta]:
            giusti += 1
        else:
            errori.append("%s scambiato per %s" % (r["foto"], stima))
    return giusti / len(righe), errori


def analizza(a):
    cartella = a.cartella_prove
    sfondo = cv2.imread(os.path.join(cartella, "sfondo.png"))
    if sfondo is None:
        sys.exit("Manca sfondo.png in %s" % cartella)
    mm = scala_mm(cartella, sfondo, a.soglia)
    controllo = os.path.join(cartella, "controllo")
    os.makedirs(controllo, exist_ok=True)

    righe, mancate = [], []
    for nome in sorted(os.listdir(cartella)):
        if not nome.endswith(".png") or nome in ("sfondo.png", "moneta.png"):
            continue
        parti = nome[:-4].split("_")
        if len(parti) < 4 or parti[0] not in PEZZI or parti[1] not in COLORI:
            continue
        img = cv2.imread(os.path.join(cartella, nome))
        m = misura(img, sfondo, a.soglia, mm)
        if m is None:
            mancate.append(nome)
            continue
        vista = img.copy()
        cv2.drawContours(vista, [m["contorno"]], -1, (0, 0, 255), 2)
        box = cv2.boxPoints(m["rettangolo"]).astype(np.int32)
        cv2.drawContours(vista, [box], -1, (0, 255, 0), 1)
        cv2.putText(vista, "%.0f x %.0f mm  L %.0f" % (m["lunghezza_mm"], m["larghezza_mm"],
                    m["luminosita"]), (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        cv2.imwrite(os.path.join(controllo, nome[:-4] + ".jpg"), vista)
        righe.append({"foto": nome, "pezzo": parti[0], "colore": parti[1],
                      "lunghezza_mm": round(m["lunghezza_mm"], 1),
                      "larghezza_mm": round(m["larghezza_mm"], 1),
                      "area_mm2": round(m["area_mm2"]), "luminosita": round(m["luminosita"], 1),
                      "tempo_ms": round(m["tempo_ms"], 1)})
    if not righe:
        sys.exit("Nessun pezzo trovato nelle foto: controlla sfondo e --soglia.")

    with open(os.path.join(cartella, "risultati.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(righe[0].keys()))
        w.writeheader()
        w.writerows(righe)

    md = ["# Prova di riconoscimento: %s" % os.path.basename(os.path.normpath(cartella)), "",
          "Scala: %.3f mm per pixel (moneta da 2 euro). Foto analizzate: %d. Senza pezzo "
          "trovato: %s." % (mm, len(righe), ", ".join(mancate) or "nessuna"), "",
          "| pezzo | colore | foto | lunghezza mm | larghezza mm | area mm² | luminosità |",
          "|---|---|---|---|---|---|---|"]
    for p in PEZZI:
        for c in COLORI:
            g = [r for r in righe if r["pezzo"] == p and r["colore"] == c]
            if not g:
                continue
            fmt = lambda k, d=0: "%s (%s–%s)" % tuple(
                ("%%.%df" % d) % v for v in (statistics.mean(r[k] for r in g),
                                            min(r[k] for r in g), max(r[k] for r in g)))
            md.append("| %s | %s | %d | %s | %s | %s | %s |" % (
                p, c, len(g), fmt("lunghezza_mm", 1), fmt("larghezza_mm", 1),
                fmt("area_mm2"), fmt("luminosita")))

    acc_t, err_t = classifica_loo(righe, ["lunghezza_mm", "larghezza_mm", "area_mm2"], "pezzo")
    acc_c, err_c = classifica_loo(righe, ["luminosita"], "colore")
    tempi = sorted(r["tempo_ms"] for r in righe)
    md += ["", "## Si distinguono?", "",
           "- **Tipo** (lunghezza, larghezza, area; centroide più vicino, lascia-uno-fuori): %s"
           % ("%.0f%% giusti" % (100 * acc_t) if acc_t is not None else "servono più foto"),
           "- **Colore** (luminosità): %s"
           % ("%.0f%% giusti" % (100 * acc_c) if acc_c is not None else "servono più foto"),
           "- Tempo di analisi per foto su questo computer: mediana %.0f ms, massimo %.0f ms"
           % (tempi[len(tempi) // 2], tempi[-1])]
    if err_t or err_c:
        md += ["", "Errori:"] + ["- " + e for e in err_t + err_c]
    md += ["", "Controlla le immagini in `controllo/`: il contorno rosso deve seguire il pezzo "
           "(niente ombre, niente pezzi tagliati). Con poche foto per pezzo il risultato è "
           "solo indicativo."]
    testo = "\n".join(md) + "\n"
    with open(os.path.join(cartella, "riepilogo.md"), "w", encoding="utf-8") as f:
        f.write(testo)
    print(testo)
    print("File: %s, %s, cartella %s" % (os.path.join(cartella, "risultati.csv"),
                                         os.path.join(cartella, "riepilogo.md"), controllo))


# ---------------------------------------------------------------- comandi
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="comando", required=True)
    for nome in ("anteprima", "acquisisci"):
        s = sub.add_parser(nome)
        s.add_argument("--camera", type=int, default=0, help="indice della webcam (0 = /dev/video0)")
        s.add_argument("--larghezza", type=int, default=1920)
        s.add_argument("--altezza", type=int, default=1080)
        s.add_argument("--non-bloccare", action="store_true",
                       help="lascia attivi esposizione e bilanciamento automatici della webcam")
        if nome == "acquisisci":
            s.add_argument("--vista", choices=sorted(POSE), required=True,
                           help="alto = webcam sopra, pezzi coricati; lato = webcam di lato, pezzi in piedi")
            s.add_argument("--ripetizioni", type=int, default=3, help="posizioni per pezzo")
            s.add_argument("--cartella", default="prove")
    s = sub.add_parser("analizza")
    s.add_argument("cartella_prove")
    s.add_argument("--soglia", type=float, default=30.0,
                   help="differenza di colore dallo sfondo (più alta = meno ombre, più bassa = più dettagli)")
    a = ap.parse_args()
    {"anteprima": anteprima, "acquisisci": acquisisci, "analizza": analizza}[a.comando](a)


if __name__ == "__main__":
    main()
