# 2026-11-21 · Più re in piedi senza bloccare gli spiombati

> Ipotesi da simulazione, non validazione. Forme intermedie, masse, baricentro e attrito
> dei pezzi non sono misurati. Nessuna prova fisica registrata finora in
> `dati/prove_guida.csv`: appena ce ne saranno, prevalgono su questi numeri.

**Obiettivo (misurabile).** Con canale 38 e **con entrambi gli attriti** (0,25 e 0,4):
re piombato in piedi ≥ 30% (la base migliore della campagna del 2026-11-19 era 12%),
spiombati bloccanti ≤ 20% complessivi, nessun altro pezzo piombato peggiore della linea
di base.

**Ipotesi.**
1. La guida attuale con B5 dà 0% per tutti (campagna 2026-11-19): si parte senza B5 e
   senza soglia. Il re (H 95) non passa comunque sotto una B5 alta 60 all'ingresso.
2. Analisi dei lanci senza B5: i re (e gli spiombati) che si fermano restano **a ponte sul
   cambio di pendenza** rampa → uscita (baricentro 5–35 mm prima dello spigolo, base già
   sul piano C). Conta quindi la **velocità di arrivo**: inclinazione e lunghezza della rampa.
3. Il re che si raddrizza sul piano C cade poi di lato o in avanti: guide C2 più alte
   (oggi 22 mm, il baricentro del re piombato è a ~17 mm ma il pezzo è alto 95) potrebbero
   sostenerlo mentre si assesta.

Griglia comune: canale 38 (l'unico in cui passa la base del re, 36 mm), attrito 0,25 e
0,4, senza B5, soglia 0, salvo dove indicato. 3 lanci del protocollo + 40 casuali
(giri 1–3) o + 100 casuali (verifica finale) per pezzo, massa e variante. Stessi semi per
varianti con la stessa griglia (confronto appaiato).

## Comandi

Tutti dalla radice del repo; `G="--canali 38 --attriti 0.25,0.4"`, uscite in
`simulazione/risultati/2026-11-21_re_<nome>`.

```bash
# controllo override
simulazione/.venv/bin/python simulazione/simula.py --rapido --senza-b5 --soglia 0 --pezzi re \
    --override simulazione/varianti/2026-11-21_re-in-piedi_c2_45.json --uscita simulazione/risultati/re_prova_rapida
# linea di base (20°, 25°)
simulazione/.venv/bin/python simulazione/simula.py $G --inclinazioni 20,25 --uscita .../2026-11-21_re_base_attuale
simulazione/.venv/bin/python simulazione/simula.py $G --inclinazioni 20,25 --senza-b5 --soglia 0 --uscita .../2026-11-21_re_base_senzab5
# giro 1 (20°, 25°; un parametro alla volta)
... --inclinazioni 20,25 --senza-b5 --soglia 0 --override simulazione/varianti/2026-11-21_re-in-piedi_{c2_45,uscita_70,rampa_260,b3_30}.json
... --inclinazioni 20,25 --senza-b5 --soglia 6                                        # soglia6
... --inclinazioni 20,25 --soglia 0 --override simulazione/varianti/esempio_b5_alta.json  # b5_alta60
... --inclinazioni 30 --senza-b5 --soglia 0                                           # incl30
# giro 2 (30°, 35°)
... --inclinazioni 30,35 --senza-b5 --soglia 0 [--override ..._{rampa_260,b3_30,c2_45}.json]   # g2_base, g2_*
... --inclinazioni 25,30 --senza-b5 --soglia 0 --override ..._rampa_340.json                   # g2_rampa_340
# giro 3 (30°, 35°)
... --inclinazioni 30,35 --senza-b5 --soglia 0 --override ..._{c2_35,c2_60,c2_45_rampa_260,c2_45_b3_30}.json
# verifica finale (30°, 35°, 100 casuali)
... --inclinazioni 30,35                                                    # fin_attuale (40 casuali)
... --inclinazioni 30,35 --senza-b5 --soglia 0 --casuali 100                # fin_senzab5
... --inclinazioni 30,35 --senza-b5 --soglia 0 --casuali 100 --override ..._{c2_45,c2_45_rampa_240,c2_45_rampa_260,c2_45_rampa_340}.json
```

File di override (in questa cartella, prefisso `2026-11-21_re-in-piedi_`):
`c2_35`, `c2_45`, `c2_60` (`uscita_C.guida_altezza`), `uscita_70` (`uscita_C.lunghezza`),
`rampa_260`, `rampa_340` (`rampa.lunghezza`), `b3_30` (`rampa.guida_base_altezza`),
`c2_45_b3_30`, `c2_45_rampa_240`, `c2_45_rampa_260`, `c2_45_rampa_340`.

## Risultati

### Giri 1–3 (43 lanci per cella): re piombato in piedi e spiombati bloccanti

| variante | incl. | re (μ 0,25 / 0,4) | minimo (0,25 / 0,4) | spiombati bloccanti (0,25 / 0,4) |
|---|---|---|---|---|
| guida attuale (B5 + soglia 3) | 20–25° | 0 / 0 | 0 / 0 | 45 / 48 (+ 95% dei pezzi alti `non_entra`) |
| senza B5 (base) | 20° | 14 / 7 | 14 / 2 | 15 / 99 |
| senza B5 (base) | 25° | 7 / 9 | 7 / 9 | 10 / 76 |
| C2 45 | 25° | 5 / 7 | 5 / 7 | 10 / 77 |
| uscita C 70 (fermo più vicino) | 25° | 5 / 9 | 5 / 9 | 10 / 77 |
| B3 30 | 25° | 9 / 9 | 9 / 9 | 11 / 71 |
| rampa 260 | 25° | 5 / 28 | 5 / 12 | 5 / 36 |
| soglia 6 mm | 20–25° | 0–5 | 0 | 92–99 |
| B5 alta 60 (esempio) | 20–25° | 0 | 0 | 1–3 / 52–72 |
| senza B5 | 30° | 16 / 14 | 16 / 9 | 10 / 26 |
| senza B5 | 35° | 19 / 16 | 19 / 14 | 9 / 22 |
| rampa 260 | 30° | 19 / 16 | 19 / 12 | 3 / 9 |
| rampa 340 | 30° | 35 / 12 | 28 / 9 | 1 / 3 |
| C2 35 | 30° / 35° | 26 / 28 · 40 / 42 | 26 / 19 · 37 / 28 | 5 / 28 · 2 / 22 |
| C2 45 | 30° / 35° | 28 / 28 · 47 / 44 | 28 / 21 · 47 / 26 | 5 / 29 · 2 / 23 |
| C2 60 | 30° / 35° | 28 / 30 · 49 / 49 | 28 / 23 · 49 / 28 | 5 / 29 · 2 / 24 |
| C2 45 + B3 30 | 30° / 35° | 37 / 23 · 49 / 40 | 37 / 23 · 47 / 23 | 3 / 29 · 3 / 24 |
| C2 45 + rampa 260 | 30° / 35° | 51 / 35 · 56 / 23 | 44 / 23 · 42 / 16 | 2 / 10 · 2 / 12 |

### Verifica finale (103 lanci per cella, 30°, canale 38)

Celle: **piombato** in piedi / bloccato · **spiombato** in piedi / bloccato (%). `ne` = non entra.

Attrito 0,25:

| variante | pedone | torre | cavallo | alfiere | regina | re |
|---|---|---|---|---|---|---|
| guida attuale (n=43) | 0/100 · 0/100 | 0/95 · 0/98 | 0/72 · 0/60 (ne 28–40) | 0/5 · 0/5 (ne 95) | 0/5 · 0/5 (ne 95) | 0/2 · 0/2 (ne 98) |
| senza B5, 20° (n=43, rif. 2026-11-19) | 51/0 · 5/2 | 28/5 · 5/5 | 28/2 · 0/14 | 35/2 · 0/9 | 19/7 · 0/28 | 14/21 · 0/30 |
| senza B5 | 48/0 · 0/1 | 63/8 · 0/5 | 48/8 · 0/7 | 39/6 · 0/13 | 33/8 · 0/18 | 20/27 · 0/28 |
| C2 45 | 48/0 · 0/0 | 72/0 · 0/1 | 53/5 · 0/6 | 55/0 · 0/3 | 49/7 · 0/10 | 28/12 · 0/11 |
| **C2 45 + rampa 240** | 49/0 · 0/0 | 71/0 · 0/0 | 47/5 · 0/3 | 53/0 · 0/2 | 51/4 · 0/6 | **50/7** · 0/6 |
| C2 45 + rampa 260 | 48/0 · 0/0 | 73/0 · 0/0 | 49/3 · 0/2 | 52/1 · 0/1 | 50/4 · 0/5 | 54/4 · 0/6 |

Attrito 0,4:

| variante | pedone | torre | cavallo | alfiere | regina | re |
|---|---|---|---|---|---|---|
| guida attuale (n=43) | 0/100 · 0/100 | 0/95 · 0/100 | 0/58 · 0/65 (ne 35–40) | 0/5 · 0/5 (ne 95) | 0/5 · 0/5 (ne 95) | 0/2 · 0/2 (ne 98) |
| senza B5, 20° (n=43, rif. 2026-11-19) | 16/72 · 0/98 | 7/86 · 0/100 | 7/79 · 0/100 | 7/56 · 0/100 | 2/70 · 0/98 | 7/79 · 0/100 |
| senza B5 | 35/4 · 0/4 | 36/4 · 0/10 | 29/8 · 0/19 | 17/4 · 0/22 | 12/14 · 0/53 | 15/17 · 0/69 |
| C2 45 | 36/3 · 0/4 | 48/5 · 0/9 | 43/7 · 0/21 | 32/5 · 0/23 | 32/8 · 0/60 | 25/19 · 0/81 |
| **C2 45 + rampa 240** | 41/3 · 1/5 | 51/5 · 0/2 | 38/15 · 0/8 | 33/16 · 0/6 | 26/7 · 0/17 | **27/19** · 0/38 |
| C2 45 + rampa 260 | 45/2 · 0/1 | 52/6 · 0/1 | 39/16 · 0/9 | 26/16 · 0/9 | 28/15 · 0/15 | 27/18 · 0/34 |

Sintesi (30°, piombati; minimo · media · spiombati bloccanti, μ 0,25 / 0,4):

| variante | minimo | media | spiombati bloccanti |
|---|---|---|---|
| guida attuale | 0 / 0 | 0 / 0 | 45 / 46 (+ non entrano) |
| senza B5 | 20 / 12 | 42 / 24 | 12 / 30 |
| C2 45 | 28 / 25 | 51 / 36 | 5 / 33 |
| **C2 45 + rampa 240** | **47 / 26** | 53 / 36 | **3 / 13** |
| C2 45 + rampa 260 | 48 / 26 | 54 / 36 | 2 / 11 |
| C2 45 + rampa 340 | 41 / 17 | 52 / 32 | 2 / 6 |

A 35° le stesse varianti danno minimi più bassi con μ 0,4 (15–30%): 30° è l'inclinazione
più equilibrata.

## Lettura critica

- **Meccanismo ipotizzato.** Il re piombato coricato con la base a valle si raddrizza
  quando la base frena sul piano orizzontale e la testa prosegue; a 20–25° arriva o troppo
  lento (si ferma a ponte sullo spigolo) o, con μ 0,25, troppo veloce e supera la
  verticale. Le guide C2 alte 35–60 mm lo trattengono mentre oscilla: da 22 a 35 mm il
  guadagno è grande, oltre 45 quasi nullo. I re contati «in piedi» sono davvero dritti
  (mediana 0° di inclinazione residua; 2 su 63 oltre 12°), non appoggiati alle guide.
- **Rampa più lunga** = più velocità allo spigolo: è ciò che sblocca gli spiombati
  (re spiombato bloccato a μ 0,4: 81% → 38%). Con 340 mm gli spiombati non si bloccano
  quasi più, ma alfiere e regina piombati calano: c'è una finestra di velocità.
- **Dipendenza dall'attrito.** Con μ 0,25 la variante raccomandata è buona per tutti
  (minimo 47%, bloccanti 3%). Con μ 0,4 il re resta al 27% e **il re spiombato si blocca
  ancora nel 38% dei lanci** (regina spiombata 17%): l'obiettivo «nessuno spiombato
  bloccato» **non è raggiunto** con attrito alto. Sono ancora fermi a ponte sullo spigolo
  rampa → uscita, che nessun parametro attuale di CONFIG può modificare.
- **Regressioni.** Rispetto a «senza B5» a 30°: nessun pezzo piombato peggiora in % in
  piedi. Con μ 0,4 cavallo e alfiere piombati si fermano un po' più spesso (bloccati
  15–16% contro 4–8%). C2 45 da sola, con μ 0,4, peggiora gli spiombati alti (re 69 → 81%
  bloccati): va abbinata alla rampa più lunga.
- **Scartate**: soglia 6 mm (blocca quasi tutto), B5 alta 60 (re e regina 0%), fermo più
  vicino (uscita C 70: nessun effetto), B3 30 (effetto piccolo, dentro il rumore).
- **Rumore**: con 103 lanci per cella l'incertezza è circa ±5 punti; con 43 lanci circa
  ±7. Differenze inferiori a ~10 punti non vanno lette come reali.
- La guida attuale sottostima il blocco: alfiere, regina e re (piombati e spiombati)
  per il 95–98% `non_entra`, cioè si incastrano già all'ingresso di B5.

## Conclusione (provvisoria)

Variante più **promettente in simulazione**: senza B5, senza soglia, canale 38,
**rampa a 30°**, `rampa.lunghezza` 240 (massimo che sta in un A4: area utile 257 −
etichetta 11), `uscita_C.guida_altezza` 45. Re piombato in piedi 50% (μ 0,25) / 27%
(μ 0,4), contro 0% della guida attuale e 14% / 7% della migliore configurazione del
2026-11-19. Rampa 260 dà numeri equivalenti ma il piano B1 non sta più in un A4.

Modifiche a CONFIG **proposte, non applicate** (decisione dell'utente; da verificare con
`python3 genera_svg.py` che B1 e B2 stiano ancora nell'A4):
- `uscita_C.guida_altezza`: 22 → 45;
- `rampa.lunghezza`: 180 → 240;
- `gamba_B6.altezze`: aggiungere (o sostituire con) un gradino per 30° con la rampa da 240;
- `rampa.canale`: tenere 38 (con 30 e 34 re e regina non passano in piedi);
- B5 e soglia: non montarle per questa prova (restano disegnate, sono removibili).

Idea da modellare in una prossima campagna (oggi non è un parametro di CONFIG né del
modello): **raccordo o piccolo gradino in discesa** tra rampa e uscita C, per eliminare
il «ponte» sullo spigolo che blocca gli spiombati con attrito alto.

## Prova fisica proposta

1. **Prima misura** (pochi minuti, decide quale colonna della tabella vale): attrito
   pezzo–cartone. Pezzo in piedi su un cartone che si inclina piano finché scivola;
   attrito ≈ tan dell'angolo. Ripetere con re piombato, re spiombato (se disponibile) e
   pedone, anche coricati.
2. **Prova rapida senza ritagliare la rampa**: guida attuale senza B5 e senza soglia,
   canale 38, rampa a 30° (rialzare con libri o un blocchetto), guide C2 rialzate a 45 mm
   con una striscia di cartone incollata o nastrata. Lanci (protocollo di
   `costruzione/protocollo_prova.md`): re, regina e pedone piombati, 10 lanci per ciascuno
   dei tre orientamenti (già verticale, coricato base a valle, coricato testa a valle);
   poi re e regina spiombati, stessi orientamenti, contando come `incastrato` quelli che
   restano fermi sullo spigolo rampa → uscita.
3. Se il re supera ~3 su 10 in piedi, ritagliare B1/B2/B3 da 240 mm e ripetere lo stesso
   protocollo.
4. Registrare ogni serie in `dati/prove_guida.csv` (inclinazione 30, canale 38; colonne
   `guida_ingresso_mm`/`guida_uscita_mm` vuote perché B5 è tolta; in `note`: «senza B5;
   senza soglia; C2 45 mm; rampa 180|240 mm; piombato|spiombato»).
