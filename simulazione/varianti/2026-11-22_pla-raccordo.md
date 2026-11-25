# 2026-11-22 · Guida stampata in PLA: raccordo, uscita, inclinazione

> Ipotesi da simulazione, non validazione. Attrito, masse, baricentro, forme intermedie dei
> pezzi e rimbalzo **non sono misurati**. Nessuna prova fisica registrata in
> `dati/prove_guida.csv`: appena ce ne saranno, prevalgono su questi numeri.

> **Revisione del 2026-11-23.** Una revisione indipendente ha trovato tre problemi importanti nelle
> conclusioni del 2026-11-22, qui corretti: (1) la metrica «in piedi all'uscita» sovrastimava il
> risultato con attrito aderente (molti pezzi si fermano a metà del piano d'uscita): la metrica
> primaria è ora **«in piedi e in fondo»**; (2) la «verifica finale» non era indipendente
> dall'esplorazione (43 lanci su 103 identici, variante scelta tra una ventina sugli stessi
> semi): è stata rifatta con **semi diversi**; (3) la raccomandazione dipendeva dallo spigolo
> perfetto e dall'uscita a 6° senza prova di alternative realistiche: sono state provate. Le
> sezioni «Risultati dell'esplorazione» e «Verifica su semi indipendenti» riportano i numeri
> corretti; i numeri del 2026-11-22 che sono cambiati sono indicati come tali.

**Contesto.** Decisione dell'utente (2026-11-22): la guida sarà stampata in 3D in PLA
(Ultimaker 3, piatto 200×200 mm; oltre ~190 mm la rampa si stampa in due tratti). Pezzi di
plastica cava, piombati o spiombati; base col feltro o, se il feltro manca, di plastica
nuda. Il modello dei materiali è nuovo (vedi `simulazione/README.md`): attrito **feltro–PLA**
e **plastica–PLA** al posto dell'attrito unico del cartone.

**Obiettivo (misurabile, adattato).** Canale 38, sei pezzi, due angoli di attrito:
«scivoloso» (feltro 0,20 · plastica 0,30) e «aderente» (feltro 0,35 · plastica 0,50),
ipotesi da sostituire con misure.
1. piombati con feltro: minimo di **«in piedi e in fondo»** il più alto possibile (riferimento ≥ 40%)
   in entrambi gli angoli. «In piedi e in fondo» = in piedi all'uscita **e** arrivato vicino al fermo
   (metà base + 5 mm): un pezzo in piedi fermo a metà del piano d'uscita ostruirebbe il successivo.
   Si riporta anche «in piedi all'uscita»;
2. spiombati bloccanti: **media sui sei pezzi ≤ 5%** in entrambi gli angoli, con feltro e senza.
   Il valore per singolo pezzo può arrivare al 6–7% e con 103 lanci non è distinguibile dal 5%
   (limite superiore al 95% di circa 13% per 7 lanci su 103);
3. riportare «arriva in fondo».
Adattamento motivato: dopo i primi giri il riferimento 40% si è rivelato fuori portata con
l'attrito «aderente», quindi il confronto tra varianti usa il minimo e i bloccanti in tabella
senza soglia rigida.

**Rumore.** Il «±5 punti» scritto il 2026-11-22 era circa un errore standard. L'intervallo
binomiale al 95% (Wilson) è circa ±10 punti a 103 lanci per pezzo e ±15 punti a 43 lanci (per
p ≈ 50%); per un minimo scelto tra sei pezzi l'intervallo è ancora più incerto. Nelle tabelle
un asterisco (*) segna le differenze dalla linea di base con intervalli al 95% disgiunti.
Differenze senza asterisco **non vanno lette come effetti**.

**Linea di base.** Senza B5, soglia 0, canale 38, 30°, rampa 240, C2 45, pareti 2,4 mm,
raccordo R = 0 (spigolo vivo), uscita orizzontale, guide B3 come la sagoma (fino a L−30).

**Ipotesi.**
1. Un raccordo rampa→uscita evita che il pezzo resti «a ponte» sullo spigolo vivo.
2. Contano la velocità all'arrivo e l'attrito: con 0,50 sulla plastica a 30° la rampa
   accelera pochissimo (g(sin 30° − 0,5 cos 30°) = 0,66 m/s²).
3. Un'inclinazione maggiore e un'uscita in leggera discesa dovrebbero aiutare con l'attrito alto.

## Comandi

Dalla radice del repo; `G="--canali 38 --attriti-pla 0.20/0.30,0.35/0.50 --basi feltro,plastica --senza-b5 --soglia 0"`,
override `simulazione/varianti/2026-11-22_pla-raccordo_<nome>.json`, uscita
`simulazione/risultati/2026-11-22_pla_<nome>`. Giri 1–2: 3 lanci del protocollo + 40 casuali
(2064 lanci per variante), stessi semi, `--inclinazioni 30` salvo dove indicato.

```bash
simulazione/.venv/bin/python simulazione/simula.py $G --inclinazioni 30 --casuali 40 \
    --override simulazione/varianti/2026-11-22_pla-raccordo_base.json --uscita simulazione/risultati/2026-11-22_pla_base
# idem per: r10 r20 r40 r60 usc3 usc6 guide l180 ...
# inclinazione: --inclinazioni 25 (i25), --inclinazioni 35 (i35, i35_usc3, i35_usc6, i35_usc6_guide)
# verifica finale del 2026-11-22 (100 casuali, NON indipendente: stessi semi dell'esplorazione):
simulazione/.venv/bin/python simulazione/simula.py $G --inclinazioni 35 --casuali 100 \
    --override simulazione/varianti/2026-11-22_pla-raccordo_i35_usc6_guide.json --uscita simulazione/risultati/2026-11-22_pla_fin_i35_usc6_guide
# sensibilità al rimbalzo (20 casuali):
simulazione/.venv/bin/python simulazione/simula.py $G --inclinazioni 35 --casuali 20 \
    --override simulazione/varianti/2026-11-22_pla-raccordo_i35_usc6_guide_rimb05.json --uscita simulazione/risultati/2026-11-22_pla_rimb05
```

**Verifica su semi indipendenti (2026-11-23).** `--semi-offset 100000` dà lanci nuovi.
Ogni corsa è divisa per angolo di attrito (un comando per volta, entro i tempi): con
`S=0.20/0.30` (suffisso `_s`) e `S=0.35/0.50` (suffisso `_a`).

```bash
# 100 casuali, basi feltro e plastica (uscita ..._pla_ind_<nome>_s e _a):
for S in 0.20/0.30 0.35/0.50; do   # una corsa per volta
  simulazione/.venv/bin/python simulazione/simula.py --canali 38 --attriti-pla $S --basi feltro,plastica \
    --senza-b5 --soglia 0 --inclinazioni 35 --casuali 100 --semi-offset 100000 \
    --override simulazione/varianti/2026-11-22_pla-raccordo_i35_usc6_guide.json \
    --uscita simulazione/risultati/2026-11-22_pla_ind_i35_usc6_guide_<s|a>
done
# idem: base (--inclinazioni 30, override base), i35_guide (solo _s, 100 casuali; interrotta prima di _a)
# 40 casuali, solo base con feltro (uscita ..._pla_ind40_<nome>_s e _a):
#   base, i35_guide, i35_usc3_guide, i35_usc6_guide_r3  (--basi feltro --casuali 40 --semi-offset 100000)
```

File di override (questa cartella, prefisso `2026-11-22_pla-raccordo_`): `base`, `r10`, `r20`,
`r40`, `r40_passo1` (controllo, non eseguito), `r60`, `usc3`, `usc6`, `guide`, `l180`, `l300`,
`l360` (non eseguiti), `c2_35`, `c2_60` (non eseguiti), `i25`, `i35`, `i35_usc3`, `i35_usc6`,
`i35_usc6_guide`, `i35_usc6_guide_rimb05`; nuovi del 2026-11-23: `i35_guide` (35° + guide
continue, uscita orizzontale), `i35_usc3_guide`, `i35_usc6_guide_r3`, `i35_usc6_guide_r5`
(non eseguito).

Regressione sul codice (uscita `simulazione/risultati/2026-11-22_regressione_prima` e
`_dopo2`): 104 lanci su 104 identici con attrito uniforme e parametri di stampa di default
(rifatta il 2026-11-23 dopo le modifiche a `simula.py`: metrica, `--semi-offset`, riepilogo).
Comando: `--pezzi pedone,re --inclinazioni 30 --canali 38 --attriti 0.25,0.4 --senza-b5 --soglia 0
--casuali 10` con override `{"uscita_C": {"guida_altezza": 45.0}, "rampa": {"lunghezza": 240.0}}`,
confronto di esito, t, x_mm e asse_z con il codice precedente.

**Tempi.** A macchina poco carica un giro da 2064 lanci richiede circa 3 minuti (180 s misurati);
con la macchina carica o termicamente limitata la stessa corsa è arrivata a 20 minuti e la
verifica a 100 casuali a 42 minuti. Una prova con `nohup` ha lasciato processi orfani che
rallentavano le corse successive: lanciare le corse come comando in background, non con `&` o `nohup`.

## Risultati dell'esplorazione (43 lanci per pezzo, stessi semi per tutte le varianti)

> Queste corse hanno scelto la variante da verificare: i numeri sono **ottimistici per la
> variante vincitrice** (maledizione del vincitore) e il confronto con la base usa gli stessi
> semi (appaiato, ma non indipendente dalla scelta). Intervalli al 95% circa ±15 punti.
> Rilette il 2026-11-23 con la metrica «in piedi e in fondo» (stesse corse, stessi file `esiti.csv`).

S = scivoloso, A = aderente. *Min. in piedi* = pezzo peggiore tra i piombati con feltro (in piedi
all'uscita). *Min. in piedi e in fondo* = idem con la metrica primaria (tra parentesi quadre
l'intervallo al 95% del pezzo peggiore), con feltro e con la base di plastica. *Bloccanti* = media
sui sei pezzi spiombati (tra parentesi il pezzo peggiore). *In fondo* = tutti i lanci piombati /
spiombati (base con feltro) finiti vicino al fermo. `*` = intervallo al 95% disgiunto da quello della base.

| variante | att. | min. in piedi, feltro | min. in piedi e in fondo, feltro [IC 95%] | min. in piedi e in fondo, plastica | bloccanti feltro (max) | bloccanti plastica (max) | in fondo piomb. / spiomb. (feltro) |
|---|---|---|---|---|---|---|---|
| **base 30°** | S | 37 | 23 [13–38] | 0 | 1.2 (5) | 7.8 (19) | 82 / 86 |
|  | A | 26 | 0 [0–8] | 0 | 50.8 (98) | 85.7 (98) | 10 / 1 |
| R 10 | S | 33 | 7 [2–19] | 2 | 15.1 (33)* | 23.3 (42)* | 57 / 47 |
|  | A | 21 | 0 [0–8] | 0 | 73.6 (98)* | 93.4 (98)* | 14 / 1 |
| R 20 | S | 21 | 9 [4–22] | 9 | 13.6 (28)* | 18.2 (30)* | 77 / 55 |
|  | A | 19 | 0 [0–8] | 0 | 69.8 (98)* | 91.9 (98) | 14 / 3 |
| R 40 | S | 16 | 12 [5–24] | 5 | 8.5 (23)* | 12.8 (26) | 81 / 79 |
|  | A | 16 | 0 [0–8] | 0 | 69.4 (98)* | 95.3 (100)* | 14 / 3 |
| R 60 | S | 16 | 12 [5–24] | 9 | 5.4 (12) | 7.8 (16) | 86 / 90 |
|  | A | 14 | 0 [0–8] | 0 | 76.4 (98)* | 96.9 (98)* | 17 / 5 |
| uscita 3° | S | 23 | 12 [5–24] | 9 | 1.6 (5) | 7.8 (19) | 88 / 90 |
|  | A | 30 | 0 [0–8] | 0 | 39.9 (95) | 72.9 (98)* | 11 / 2 |
| uscita 6° | S | 16 | 14 [7–27] | 16 | 1.9 (7) | 4.3 (12) | 89 / 93 |
|  | A | 30 | 2 [0–12] | 0 | 23.6 (84)* | 53.5 (98)* | 24 / 4 |
| guide continue | S | 33 | 28 [17–43] | 0 | 1.2 (5) | 2.3 (7)* | 87 / 92 |
|  | A | 23 | 0 [0–8] | 0 | 49.6 (98) | 84.9 (98) | 10 / 1 |
| 25° | S | 14 | 7 [2–19] | 0 | 2.3 (7) | 7.4 (16) | 62 / 60 |
|  | A | 9 | 0 [0–8] | 0 | 93.4 (98)* | 100.0 (100)* | 3 / 1 |
| 35° | S | 47 | 33 [20–47] | 2 | 2.7 (7) | 5.0 (12) | 87 / 90 |
|  | A | 28 | 0 [0–8] | 0 | 13.2 (33)* | 49.6 (81)* | 18 / 3 |
| 35° + uscita 3° | S | 42 | 40 [26–54] | 9 | 1.6 (5) | 2.7 (9) | 93 / 95 |
|  | A | 30 | 0 [0–8] | 0 | 10.5 (28)* | 27.5 (63)* | 20 / 8 |
| 35° + uscita 6° | S | 30 | 28 [17–43] | 14 | 1.9 (7) | 3.9 (9) | 93 / 96 |
|  | A | 23 | 2 [0–12] | 0 | 9.7 (28)* | 17.8 (56)* | 36 / 15 |
| 35° + uscita 6° + guide continue | S | 37 | 37 [24–52] | 30* | 1.9 (5) | 3.1 (9) | 97 / 97 |
|  | A | 26 | 2 [0–12] | 0 | 3.9 (14)* | 12.8 (49)* | 41 / 15 |
| rampa 180 | S | 26 | 7 [2–19] | 0 | 3.9 (12) | 16.7 (37)* | 60 / 41 |
|  | A | 26 | 0 [0–8] | 0 | 76.7 (98)* | 93.8 (98)* | 5 / 1 |

Lettura (solo gli effetti con asterisco o molto grandi):
- Il raccordo R 10–60 mm peggiora i piombati con attrito scivoloso (minimo «in piedi e in fondo»
  23 → 7–12%, non tutti con asterisco) e aumenta i bloccanti (1,2% → 5–15%, con asterisco per R 10–40).
- **Con attrito aderente nessuna variante supera il 2% di minimo «in piedi e in fondo»**: la maggior
  parte dei pezzi contati «in piedi all'uscita» si ferma a metà del piano d'uscita. Il piano d'uscita
  a 6° non sposta un pezzo con μ ≥ 0,35 (tan 6° = 0,105); aiuta solo i **bloccanti sulla rampa**
  (50,8% → 23,6%) e il numero di pezzi che arrivano vicino al fermo (10 → 24%) grazie alla velocità
  presa sulla rampa, non perché l'uscita li spinga.
- 25° è nettamente peggiore (bloccanti aderenti 93%); 35° dimezza i bloccanti aderenti rispetto a
  30° (51% → 13%).
- Con attrito scivoloso il minimo «in piedi all'uscita» di 30° (37%) e di 35° (47%) **non è
  distinguibile** (intervalli ±15): il «35° è meglio» vale per i bloccanti con attrito aderente, non
  per il minimo con attrito scivoloso.
- Rampa 180 mm peggiore della 240 (bloccanti con attrito aderente 77% contro 51%, con asterisco;
  minimo «in piedi e in fondo» scivoloso 7 contro 23, nel rumore); 300 e 360 mm **non eseguite**
  (macchina molto carica), C2 35/60 non eseguite.
- Rimbalzo (smorzamento 0,5 contro 1, 20 casuali): nessun effetto leggibile oltre il rumore
  (in piedi piombati, media sui pezzi 52→48 S feltro, 49→51 S plastica, 38→31 A feltro, 20→24 A plastica).
- Un primo tentativo con rampa 180 mm si è bloccato per oltre mezz'ora; dopo un controllo (nessun
  blocco riproducibile) è stato aggiunto in `simula.py` il controllo dell'azzeramento dei dati
  MuJoCo (esito `instabile`, mai comparso nei risultati riportati).

## Verifica su semi indipendenti (2026-11-23)

Semi con offset 100000: nessun lancio in comune con l'esplorazione. La variante scelta
(**35° + uscita 6° + guide continue**, spigolo vivo) con 103 lanci per pezzo e le due basi;
per confronto, la linea di base 30° (uscita orizzontale, guide come la sagoma) e 35° + guide
continue senza uscita in discesa, stessi semi. Cella: **in piedi / in piedi e in fondo (piombati)
· bloccanti % (spiombati)**. Intervalli al 95% circa ±10 punti per le prime due cifre.

| condizione | variante | pedone | torre | cavallo | alfiere | regina | re |
|---|---|---|---|---|---|---|---|
| S, feltro | base 30° | 52 / 50 · 0 | 62 / 56 · 3 | 44 / 35 · 2 | 67 / 55 · 0 | 48 / 32 · 7 | 26 / 15 · 4 |
| | 35° + guide (uscita 0°) | 52 / 50 · 1 | 63 / 61 · 1 | 56 / 53 · 3 | 62 / 50 · 0 | 66 / 53 · 6 | 44 / 26 · 6 |
| | **35° + uscita 6° + guide** | 59 / 59 · 0 | 62 / 62 · 0 | 50 / 50 · 4 | 62 / 61 · 0 | 53 / 51 · 6 | 25 / 24 · 6 |
| S, plastica | base 30° | 46 / 9 · 0 | 59 / 13 · 1 | 52 / 6 · 4 | 60 / 4 · 3 | 63 / 2 · 10 | 40 / 1 · 18 |
| | 35° + guide (uscita 0°) | 47 / 22 · 0 | 56 / 26 · 0 | 55 / 24 · 5 | 67 / 14 · 0 | 50 / 6 · 7 | 39 / 1 · 12 |
| | **35° + uscita 6° + guide** | 50 / 47 · 0 | 57 / 56 · 0 | 50 / 43 · 4 | 68 / 55 · 0 | 56 / 50 · 7 | 26 / 19 · 6 |
| A, feltro | base 30° | 45 / 0 · 8 | 51 / 0 · 43 | 38 / 0 · 47 | 31 / 0 · 50 | 46 / 0 · 92 | 36 / 0 · 98 |
| | **35° + uscita 6° + guide** | 37 / 35 · 1 | 50 / 16 · 1 | 43 / 14 · 2 | 43 / 11 · 0 | 31 / 8 · 9 | 30 / 2 · 21 |
| A, plastica | base 30° | 37 / 0 · 55 | 21 / 0 · 93 | 7 / 0 · 96 | 13 / 0 · 96 | 9 / 0 · 98 | 17 / 0 · 98 |
| | **35° + uscita 6° + guide** | 35 / 0 · 3 | 30 / 0 · 0 | 19 / 0 · 8 | 17 / 0 · 7 | 16 / 0 · 23 | 20 / 0 · 50 |

(35° + guide senza uscita in discesa con attrito aderente: solo a 43 lanci, tabella sotto; la corsa
a 100 casuali con attrito aderente è stata interrotta per i tempi.)

Sintesi dei minimi e dei bloccanti (103 lanci per pezzo):

| condizione | variante | min. in piedi | min. in piedi e in fondo [IC 95%] | bloccanti media (max pezzo) | in fondo piomb. / spiomb. |
|---|---|---|---|---|---|
| S, feltro | base 30° | 26 | 15 [9–23] (re) | 2,6 (7) | 81 / 83 |
| | 35° + guide (uscita 0°) | 44 | 26 [19–35] (re) | 2,8 (6) | 89 / 91 |
| | **35° + uscita 6° + guide** | 25 | **24 [17–33] (re)** | 2,6 (6) | 95 / 96 |
| S, plastica | base 30° | 40 | 1 [0–5] (re) | 6,0 (18) | 47 / 69 |
| | 35° + guide (uscita 0°) | 39 | 1 [0–5] (re) | 3,9 (12) | 60 / 76 |
| | **35° + uscita 6° + guide** | 26 | **19 [13–28] (re)** | 2,8 (7) | 91 / 94 |
| A, feltro | base 30° | 31 | 0 [0–4] (pedone) | 56,3 (98) | 12 / 0 |
| | **35° + uscita 6° + guide** | 30 | **2 [1–7] (re)** | **5,7 (21)** | 44 / 10 |
| A, plastica | base 30° | 7 | 0 [0–4] (pedone) | 89,5 (98) | 5 / 0 |
| | **35° + uscita 6° + guide** | 16 | **0 [0–4] (pedone)** | **15,0 (50)** | 23 / 4 |

Confronto appaiato tra le alternative, 43 lanci per pezzo, base con feltro, stessi semi indipendenti
(per 35° + uscita 6° + guide sono i primi 43 lanci della corsa a 103):

| variante (semi indipendenti, 43 lanci per pezzo, base con feltro) | att. | min. in piedi | min. in piedi e in fondo [IC 95%] | bloccanti media (max pezzo) | in fondo piomb. / spiomb. |
|---|---|---|---|---|---|
| base 30° | S | 28 | 16 [8–30] (re) | 2.3 (7) | 83 / 83 |
|  | A | 30 | 0 [0–8] (pedone) | 54.7 (98) | 14 / 1 |
| 35° + guide continue (uscita 0°) | S | 44 | 26 [15–40] (re) | 2.3 (7) | 91 / 91 |
|  | A | 28 | 0 [0–8] (torre) | 16.7 (42) | 23 / 3 |
| 35° + uscita 3° + guide | S | 35 | 33 [20–47] (re) | 2.3 (7) | 95 / 97 |
|  | A | 30 | 2 [0–12] (cavallo) | 10.1 (33) | 28 / 5 |
| 35° + uscita 6° + guide (spigolo vivo) | S | 28 | 26 [15–40] (re) | 2.7 (9) | 98 / 97 |
|  | A | 28 | 5 [1–15] (re) | 6.2 (23) | 48 / 9 |
| 35° + uscita 6° + guide + R 3 | S | 33 | 30 [19–45] (cavallo) | 2.7 (9) | 96 / 95 |
|  | A | 26 | 5 [1–15] (re) | 8.1 (28) | 44 / 10 |

Lettura:
- **La verifica su semi nuovi abbassa i numeri del 2026-11-22**: minimo «in piedi all'uscita» con
  attrito scivoloso e feltro 35% → 25% (re), minimo «in piedi e in fondo» 35% → 24% [17–33];
  senza feltro 28% → 19%. Con attrito aderente 28% → 30% ma il minimo «in piedi e in fondo» è
  **2%** (era dichiarato 28%). I 35% e 28% del 2026-11-22 erano ottimistici (variante scelta
  sugli stessi semi) e usavano la metrica meno severa.
- **Il minimo dei piombati con feltro non raggiunge il 40% in nessun angolo di attrito**:
  24% (scivoloso) e 2% (aderente) in piedi e in fondo. L'obiettivo 1 **non è raggiunto**.
- **Bloccanti.** Con attrito scivoloso la media sui sei pezzi è 2,6% (feltro) e 2,8% (plastica),
  entro il 5%; per pezzo fino a 6–7%, non distinguibile dal 5% con 103 lanci. Con attrito aderente:
  5,7% con feltro (re 21%) e 15,0% senza (re 50%): obiettivo 2 **non raggiunto**.
- **L'uscita a 6° aiuta più di quanto si fosse scritto, con la metrica corretta.** Senza uscita
  in discesa, con base di plastica e attrito scivoloso il minimo «in piedi e in fondo» è 1% (re)
  contro il 19% con 6° (103 lanci; anche la base 30° dà 1%); con attrito aderente e feltro i
  bloccanti passano da 16,7% (35° + guide, 43 lanci) a 6,2% e quelli della base 30° sono 55%.
  Con attrito scivoloso e feltro 0°, 3° e 6° non sono distinguibili (minimo 26 / 33 / 26%).
  La stima del 2026-11-22 «uscita 6° peggiora il minimo con attrito scivoloso» era rumore
  (minimo «in piedi» 47 → 30 con 43 lanci, ±15).
- **Spigolo vivo contro raccordo piccolo.** R = 3 mm (arrotondamento realistico di un giunto stampato)
  non si distingue da R = 0: scivoloso minimo 30 contro 26, aderente bloccanti 8,1% contro 6,2%
  (43 lanci, differenze nel rumore). Per R ≥ 10 mm il peggioramento resta netto (esplorazione).
  La revisione aveva suggerito un peggioramento già con R = 3 (7,8% contro 3,9% a 43 lanci, base
  con altri semi): non è confermato né escluso. R = 5 mm non eseguito.
- **Angolo.** Con la metrica primaria e attrito aderente nessun angolo provato fa arrivare i pezzi
  in piedi al fermo. 40° non provato (corsa interrotta): il trend a 35° era ancora in miglioramento.

## Lettura critica

- **Il raccordo ad arco (R ≥ 10 mm) non aiuta, anzi.** Peggiora i bloccanti con effetto netto
  (asterischi nella tabella dell'esplorazione). Spiegazione plausibile (non verificata): la curva
  toglie al pezzo l'energia dell'urto sullo spigolo che lo raddrizza e lo fa arrivare più lento.
  Con lo spigolo vivo lo stacco dal piano arriva a 2–3,5 mm per 30–40 ms (controlli fisici nel
  README): è l'urto che raddrizza i pezzi, ma è anche la parte meno realistica del modello (spigolo
  infinitamente rigido, nessuna tolleranza di stampa, nessuna deformazione del PLA). Un raccordo
  piccolo (R 3 mm) non cambia i risultati oltre il rumore.
- **Con 0,50 plastica–PLA (aderente) l'attrito domina.** A 30° la maggior parte degli spiombati e
  dei piombati senza feltro si ferma sulla rampa; a 35° con uscita a 6° i bloccanti scendono ma i
  pezzi in piedi si fermano a metà del piano d'uscita (tan 6° = 0,105 < μ). Per spingere un pezzo
  lungo l'uscita servirebbe una pendenza maggiore di atan(μ) = 19° (μ 0,35) o 27° (μ 0,50): **non
  provata** (cambierebbe il carattere del modulo C). È un risultato che dipende solo dall'attrito
  ipotizzato: **misurarlo viene prima di tutto**.
- **«In fondo» è più severo di «uscita»** e va riportato sempre. Con attrito aderente e base con
  feltro, nella verifica su semi indipendenti 154 lanci «in piedi all'uscita» dei piombati su 241
  non arrivano al fermo (distanza media dal fermo 47 mm); con base di plastica sono 141 su 141
  (66 mm). Era già così nella corsa del 2026-11-22 (153 su 238 e 138 su 138).
  Con attrito scivoloso la differenza è piccola per i piombati con feltro e grande senza feltro con
  la base 30° e senza uscita in discesa.
- **Il re e la regina** sono i pezzi peggiori con attrito aderente (re spiombato senza feltro: 50%
  bloccati). Il feltro aiuta molto: con la plastica nuda l'attrito alto ferma la rampa.
- Il passaggio del raccordo e dello spigolo è sensibile ai dettagli numerici (corde più fini
  cambiano l'esito di singoli lanci): leggere solo le statistiche.
- **Selezione e rumore.** La variante scelta tra una ventina sugli stessi semi ha numeri
  ottimistici: nella verifica su semi nuovi il minimo è sceso di una decina di punti. Gli effetti
  che reggono sono quelli grandi: 25° peggiore, 35° che riduce i bloccanti con attrito aderente,
  raccordo R ≥ 10 che li aumenta, uscita a 6° che aiuta senza feltro e con attrito aderente.

## Conclusione

La raccomandazione **non cambia nei parametri** ma cambia nella forza dei numeri e in ciò che
è fisso e ciò che è intercambiabile.

Variante **più promettente in simulazione** (non validata): 35°, rampa 240 (due tratti), C2 45,
canale 38, **uscita in discesa di 6°**, guide del canale continue fino al piano d'uscita, pareti
2,4 mm, senza B5 e senza soglia. Il passaggio rampa→uscita: spigolo vivo oppure un raccordo
piccolo (R fino a ~3 mm): nel modello non si distinguono; con R ≥ 10 mm peggiora.

**Intercambiabili (requisito, non opzione):** pendenza dell'uscita (0°, 3°, 6°), giunto
rampa→uscita (spigolo e raccordo piccolo) e inclinazione della rampa (30–40°). L'ordine tra
0°, 3° e 6° dipende dall'attrito non misurato: con attrito scivoloso e feltro non si
distinguono, con base di plastica (anche scivolosa) e con attrito aderente 6° è nettamente meglio.

**Obiettivo non raggiunto**, con numeri su semi indipendenti (103 lanci per pezzo):
- minimo dei piombati con feltro «in piedi e in fondo»: **24% (scivoloso), 2% (aderente)**, contro
  il riferimento 40%; senza feltro 19% e 0%;
- bloccanti: con attrito scivoloso media 2,6% (feltro) e 2,8% (plastica), entro il 5%, per pezzo fino
  a 6–7% (non distinguibile dal 5%); con attrito aderente 5,7% con feltro (re 21%) e 15% senza (re 50%).

Con attrito aderente la variante non porta in piedi al fermo quasi nessun re o regina
(2% e 8% con feltro). I numeri dipendono soltanto dall'attrito ipotizzato, che non è misurato.

## Prova fisica proposta

1. **Misura dell'attrito** (prima di qualsiasi altra cosa): piano di PLA stampato su
   Ultimaker con la stessa superficie e lo stesso orientamento della guida, pezzo piombato appoggiato,
   inclinare lentamente e annotare l'angolo di scivolamento (attrito ≈ tan θ), almeno 5
   ripetizioni per base in feltro integro, base di plastica nuda e feltro consumato.
   Registrare in `dati/prove_guida.csv`.
2. **Rampa stampata in due tratti con giunto regolabile**, inclinazione regolabile 30–40°,
   con **parti intercambiabili**: piano d'uscita a 0°, 3° e 6° (e, se l'attrito misurato è ≥ 0,35,
   uno più ripido da provare), giunto rampa→uscita a spigolo vivo e con raccordo piccolo (R 3 mm),
   raccordo R 20 mm solo come confronto.
3. Lanciare i sei pezzi (piombati e spiombati, con e senza feltro) dall'ingresso con le tre
   partenze del protocollo (in piedi, coricato base a valle, coricato base a monte) più
   10 lanci casuali, contando in piedi all'uscita, **in piedi e arrivati al fermo**, bloccati
   (e dove) e se un pezzo fermo sul piano d'uscita ostruisce il successivo.
4. Se l'attrito misurato è vicino a 0,5, ripetere la simulazione con quei valori prima di stampare.

## Cosa non è stato fatto (2026-11-23)

- Corse a 100 casuali con attrito aderente per 35° + guide (senza uscita in discesa) e per R 3 mm
  (interrotte: la macchina era molto lenta); disponibili solo a 43 lanci con base con feltro.
- 40° (`--inclinazioni 40`) e R 5 mm, rampa 300 e 360 mm, C2 35 e 60 mm, gradino al giunto,
  pendenza dell'uscita sopra 6°.
