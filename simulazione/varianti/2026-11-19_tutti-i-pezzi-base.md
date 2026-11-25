# 2026-11-19 · Tutti i pezzi: linea di base e controprova senza B5

> Ipotesi da simulazione, non validazione. Forme intermedie, masse e attrito non misurati.

**Obiettivo.** Primo quadro con i sei pezzi del set dell'utente (piombati e spiombati), per
capire da dove parte l'esplorazione.

**Ipotesi.** B5, che scende a 22 mm, blocca tutti i pezzi, come già emerso per il pedone
(campagna del 2026-11-16). Senza B5, a decidere sono larghezza del canale (base del re
36 mm) e attrito.

## Comandi

```bash
simulazione/.venv/bin/python simulazione/simula.py --rapido --uscita simulazione/risultati/prova_rapida
simulazione/.venv/bin/python simulazione/simula.py --senza-b5 --soglia 0 --uscita simulazione/risultati/senza_b5_tutti
```

## Risultati

**Guida attuale** (B5 + soglia 3 mm, 20°, canale 34, attrito 0,25; 13 lanci per pezzo):
0% in piedi per **tutti** i pezzi. Pedone e torre si fermano sotto B5 (85%); alfiere,
regina e re per lo più `non_entra` (più alti di B5 all'ingresso). Spiombati bloccanti: 45%.

**Senza B5 e senza soglia** (griglia completa, 43 lanci per variante, pezzo e massa), le migliori:

| incl. | canale | attrito | pedone | torre | cavallo | alfiere | regina | re | minimo | spiombati bloccanti |
|---|---|---|---|---|---|---|---|---|---|---|
| 25° | 38 | 0,4 | 53% | 37% | 21% | 28% | 23% | 12% | **12%** | 76% |
| 20° | 38 | 0,25 | 65% | 28% | 21% | 33% | 14% | 12% | **12%** | 13% |
| 25° | 38 | 0,25 | 49% | 51% | 16% | 26% | 14% | 7% | **7%** | 12% |
| 25° | 34 | 0,25 | 63% | 60% | 16% | 28% | 0% | 0% | 0% | 39% |

## Conclusioni (provvisorie)

- Con canale 30 o 34, regina e re non passano in piedi (base 34 e 36 mm): per tutti i
  pezzi serve il canale da **38**, o un canale regolabile.
- Anche nel caso migliore re e regina restano sotto il 25%: la sola gravità sulla rampa
  dritta non basta per i pezzi alti. Va esplorata una geometria diversa (cambio di
  pendenza, B5 rialzata o profilata).
- L'**attrito** decide se gli spiombati bloccano la guida (13% contro 76%). È il dato da
  misurare per primo.

## Prova fisica proposta

Senza B5 e senza soglia, canale 38, rampa a 20°: re, regina e pedone piombati, coricati
con la base a valle, 5 lanci ciascuno; poi un pezzo spiombato, se disponibile.
Registrare in `dati/prove_guida.csv`. Prima ancora, misurare l'attrito: inclinare il cartone
finché il pezzo comincia a scivolare (attrito ≈ tan dell'angolo).
