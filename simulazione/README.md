# Simulazione fisica 3D

Banco di prova virtuale: simula con [MuJoCo](https://mujoco.org) il pedone che scende sulla rampa (modulo B) e arriva all'uscita (modulo C), per scartare o scegliere varianti **prima** di tagliare cartone o stampare in 3D.

> **Non valida nulla.** Attrito, rimbalzo, peso e baricentro del pedone **non sono misurati**: nel modello sono ipotesi (due distribuzioni di massa, tre attriti). I risultati sono tendenze da confermare con prove fisiche, da annotare in `../dati/prove_guida.csv`.

## Installazione (una volta)

```bash
cd guida-gravitazionale-pezzi
python3 -m venv simulazione/.venv
simulazione/.venv/bin/pip install --only-binary=:all: -r simulazione/requirements.txt
```

Con Python 3.9 su Mac Intel l'ultima versione di MuJoCo con pacchetto pronto è la 3.3.0 (fissata in `requirements.txt`).

## Uso

```bash
simulazione/.venv/bin/python simulazione/simula.py              # guida attuale, griglia completa (~1-2 min)
simulazione/.venv/bin/python simulazione/simula.py --rapido     # una variante, prova veloce
simulazione/.venv/bin/python simulazione/simula.py --senza-b5 --soglia 0 --uscita simulazione/risultati/senza_b5
simulazione/.venv/bin/python simulazione/visualizza.py          # risultati/visualizzatore.html (vista 3D dei lanci)
```

Output in `risultati/` (non versionato): `esiti.csv` (un lancio per riga), `riepilogo.md`, `traiettorie.json`, `visualizzatore.html`.

## Cosa contiene il modello

| File | Contenuto |
|---|---|
| `modello.py` | geometria della guida letta da `CONFIG` di `genera_svg.py` (B1, B2, B3, B4, B5, soglia, C1, C2) e pedone del set dell'utente (H 48,5 · base 27 · collo 9 · collare 16 · testa 15, da `dati/`) |
| `simula.py` | griglia di varianti (inclinazione 15/20/25°, canale 30/34/38, attrito 0,25/0,4/0,6, pezzo zavorrato o di legno), 3 partenze del protocollo (README §9) + lanci casuali, classificazione dell'esito |
| `visualizza.py`, `visualizzatore_modello.html` | pagina 3D (canvas 2D, funziona anche senza WebGL) che rigioca i lanci campione |

Ipotesi principali:
- **Pedone**: profilo a cilindri + testa sferica; le quote verticali dei singoli tratti non sono misurate.
- **Masse**: `legno` (densità 800 kg/m³, ~8 g, nessuna zavorra) oppure `zavorrato` (+ piombo nella base, ~22 g, baricentro a 7,7 mm dal fondo).
- **B5**: lastra piana dai 60 mm dell'ingresso ai 22 mm dell'uscita (la freccia dell'arco è ignorata). Soglia: strisciolina alta 3 mm.
- **Fermo** in fondo all'uscita C (nella prova reale: la mano o un blocchetto).

Controllo della fisica: senza B5, il pedone in piedi a 20° con attrito 0,3 accelera a 0,56–0,58 m/s² (atteso g·(sin θ − μ cos θ) = 0,59); con attrito 0,4 (> tan 20°) resta fermo. Servono `multiccd` e `noslip` (in `modello.py`): senza, il pezzo «striscia» in modo irreale.

## Prima campagna (2026-11-16)

Pedone del set dell'utente, 54 varianti × 43 lanci = 2322 lanci per scenario.

- **Guida attuale: 0 pedoni all'uscita.** 44% incastrati sotto `B5` (scende a 22 mm, sotto l'ingombro sia in piedi, 48,5, sia coricato, 27); 45% fermi per attrito (attrito ≥ tan inclinazione); 11% ancora in lento movimento dopo 4 s.
- **Senza B5 e senza soglia** (solo varianti dove il pezzo scivola): zavorrato coricato con base a valle → in piedi 9/12; base a monte → 0/24; casuali zavorrati 194/480 in piedi, di legno 19/480. Il raddrizzamento viene dal **baricentro basso** e dal **cambio di pendenza** rampa → uscita, non da B5.
- **Soglia da 3 mm**: ferma l'88% dei lanci.

Dato che manca e che conta di più: **peso e baricentro** del pedone reale (bilancia da cucina; baricentro bilanciando il pezzo coricato su una matita).
