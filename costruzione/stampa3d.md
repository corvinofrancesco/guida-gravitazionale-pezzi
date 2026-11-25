# Guida stampata in 3D (PLA): architettura proposta (rev. 2)

Proposta del 2026-11-22, rivista il 2026-11-23 dopo la revisione critica e dopo la campagna di
simulazione sul PLA. **Da approvare** prima di scrivere il generatore di STL. Nessun codice e nessun
STL in questo passo. Sostituisce il cartone come materiale della guida (decisione dell'utente del
2026-11-22); le procedure sul cartone in [procedure.md](procedure.md) restano come storico.

**Cosa è cambiato rispetto alla prima stesura** (la simulazione cambia l'architettura):

- Il **raccordo curvo `R`** (stampato di fianco, la parte più delicata) **esce dall'assieme di
  partenza**: in simulazione un raccordo con raggio ≥ 10 mm *peggiora* il passaggio, e un raccordo
  di 3 mm non si distingue dallo spigolo vivo. Il giunto rampa→uscita diventa una **versione di
  `C1`** (spigolo vivo o raggio 3 mm), intercambiabile. `R` resta solo come parte opzionale di
  confronto, con le precondizioni di §4.
- La **pendenza dell'uscita** (0 / 3 / 6°) entra nell'assieme come parte **intercambiabile**
  (`S4`), non più come variante accessoria.
- I **giunti tra tratti** ora hanno un riferimento di quota proprio (§4): tegola più appoggio sotto
  ogni giunto; la coda di rondine resta solo come ritenuta.
- **Fiancate** parametriche (una coppia per angolo, tacche a passo 60 mm lungo la pendenza),
  sempre in due pezzi (`S1` + `S1b`).
- Aggiunti il **fermo `C3`** in fondo all'uscita e un **invito svasato** (`B1i`).
- **Limite di ingombro portato a 180 mm** per parte (con brim e fermagli del vetro).
- Il kit di misura comprende ora anche la parete verticale `P5` e la misura del pezzo coricato.

## 1. Scopo e avviso

> **Il meccanismo NON è validato** ([AGENTS.md](../AGENTS.md)). Lo scopo della prima stampa è
> **un banco di prova con parti intercambiabili**, non «la guida finita». Le simulazioni sono
> ipotesi (attrito, rimbalzo, baricentro non misurati): al massimo «promettente in simulazione».
> Ogni scelta di questo documento è un'ipotesi da provare, e le parti critiche sono pensate per
> essere **ristampate da sole**.

Obiettivi della progettazione:

- lavoro manuale ridotto a **togliere dal piatto, pulire, assemblare** (niente colla, niente viti:
  incastri a coda di rondine, tegole, appoggi a tacche);
- il tempo di stampa non conta (l'utente non è presente): si ottimizzano qualità delle superfici e
  ristampabilità;
- i parametri che la simulazione non può fissare (attrito, pendenza dell'uscita, giunto
  rampa→uscita, inclinazione, lunghezza, altezza delle guide `C2`) sono **cambiabili con parti
  piccole**, non con una ristampa completa;
- **un kit di misura da stampare per primo**, che misura ciò che manca alla simulazione (attrito
  feltro–PLA e plastica–PLA, anche per il pezzo coricato, baricentro) con la stessa finitura della
  rampa.

### Cosa dice la simulazione sul PLA (registro: [`simulazione/varianti/2026-11-22_pla-raccordo.md`](../simulazione/varianti/2026-11-22_pla-raccordo.md))

Tutto **in simulazione** (MuJoCo, sei pezzi, attriti **ipotizzati e non misurati**): S = scivoloso
(feltro 0,20 · plastica 0,30), A = aderente (feltro 0,35 · plastica 0,50). Verifica su semi
indipendenti, 103 lanci per pezzo; intervalli al 95% circa ±10 punti (±15 a 43 lanci). La metrica
primaria dei piombati è «in piedi **e** arrivato vicino al fermo».

| Condizione (variante raccomandata: 35°, uscita 6°, guide continue) | Minimo piombati «in piedi e in fondo» | Bloccanti spiombati: media (peggior pezzo) |
|---|---|---|
| S, base con feltro | 24% [17–33] (re) | 2,6% (6%) |
| S, base di plastica nuda | 19% [13–28] (re) | 2,8% (7%) |
| A, base con feltro | 2% [1–7] (re) | 5,7% (21%, re) |
| A, base di plastica nuda | 0% [0–4] (pedone) | 15% (50%, re) |

Lettura prudente: **l'obiettivo non è raggiunto in nessuna condizione** (riferimento 40%); con attrito
aderente quasi nessun re o regina arriva in piedi al fermo; il minimo di sei stime rumorose è distorto
verso l'alto. Effetti che superano il rumore: 25° è nettamente peggiore; 35° dimezza i bloccanti con
attrito aderente rispetto a 30° (51% → 13% in esplorazione); il raccordo con raggio ≥ 10 mm
peggiora; il raccordo da 3 mm non si distingue dallo spigolo vivo (confronto a 43 lanci, poco
potente). **Tutto dipende dall'attrito, che non è misurato: va misurato prima di costruire** (kit
`K1`, §6). Il meccanismo resta non validato; la raccomandazione è «promettente in simulazione».

### Valori di partenza e intervalli regolabili (ipotesi)

Le parti marcate **intercambiabile** sono un **requisito**, non un'opzione: l'ordine delle
alternative dipende dall'attrito non misurato.

| Parametro | Valore iniziale | Intervallo regolabile | Come lo si regola in questo documento |
|---|---|---|---|
| Inclinazione rampa | **35°** | 30–40° (il trend a 35° era ancora in miglioramento; 40° **non provato**; 25° scartato) | coppia di fiancate `S1`+`S1b` per angolo |
| Pendenza del piano d'uscita | **6°** | 0 / 3 / 6° (e uno più ripido da provare se l'attrito misurato è ≥ 0,35) | **intercambiabile**: blocco `S4-0/3/6` |
| Giunto rampa→uscita | **spigolo vivo** | spigolo vivo oppure raggio piccolo (3 mm); raggio ≥ 10 mm sconsigliato | **intercambiabile**: `C1-r0` / `C1-r3` |
| Lunghezza rampa | **240 mm in due tratti** | 180–300 mm (180 peggiore di 240 con attrito aderente; 300 e 360 non provati) | numero di tratti `B1`/`B1h` |
| Canale (guide `B3` e `C2`) | **38 mm** | fisso (è l'unico in cui passa la base del re, ⌀36) | tratto stampato a 38 |
| Altezza guide `C2` | **45 mm** | 35–60 mm (non provato) | `C2` intercambiabili |
| Guide del canale | **continue fino al piano d'uscita** | — | integrate in `B1` e `C1`/`C2` |
| Pareti | 2,4 mm | — | |
| Soglia, `B5` | assenti | — | |
| Fermo in fondo all'uscita | blocchetto `C3` (o mano) | distanza regolabile | `C3` |
| Alimentazione | **un pezzo alla volta**, aspettare l'arrivo | — | regola di prova |
| Gradino al giunto tra tratti | 0,3 mm in discesa | 0,2–0,5; il caso peggiore −0,2 | **non ancora simulato** (opzione `gradino_giunto` pronta) |

Limiti dichiarati: l'invito svasato `B1i`, il fermo `C3` e la superficie PLA reale (rugosità,
tolleranze, spigolo non perfettamente rigido) **non sono nella simulazione**. Se l'attrito misurato
risulta alto (plastica–PLA ≥ 0,5), valutare una finitura più scivolosa o il feltro su tutti i pezzi
(con attrito aderente e base senza feltro la guida si blocca in simulazione: bloccanti 15%, re 50%).

### Dati di partenza della stampante (dalla ricerca, confidenza indicata)

| Punto | Valore | Confidenza |
|---|---|---|
| Piatto Ultimaker 3 | 215×215 mm con un solo ugello; **197×215** con entrambi; altezza 200 | alta |
| Piatto | 215×215 con un solo estrusore attivo; 197×215 con due (il «200×200» indicato all'inizio era quest'area): disattivare in Cura l'estrusore non usato | alta |
| Margine di progetto | **ogni parte ≤ 180×180×180 mm** (brim fino a 3 mm per lato, fermagli del vetro, area 197 con due estrusori: 180 + 6 = 186 lascia margine). 185 solo dopo verifica in Cura con brim e fermagli | scelta mia |
| PLA | ugello 195–205 °C, piatto 60 °C, ventola 100%, brim | alta |
| Print core | PLA ufficiale solo su **AA**; su BB «non raccomandato» (avviso giallo, possibile, più colature, nessun profilo Cura) | alta |
| Print core dell'utente | **due AA 0.4** (confermato il 2026-11-22): PLA con i profili standard; senza BB niente supporti in PVA, quindi tutte le parti senza supporti | alta |

## 2. Architettura e schema dell'assieme

**Idea.** La rampa è una fila di **tratti** uguali, ognuno con un proprio appoggio a quota
controllata; in fondo l'**uscita `C1`** (con giunto a spigolo o raggio 3 mm) poggia su un blocco
`S4` che ne fissa la pendenza; il tutto è sostenuto da due **fiancate** a tacche (una coppia per
angolo); l'imbuto poggia sulle stesse fiancate. Ogni tratto, ogni uscita e ogni coppia di guide è
**una parte a sé**, ristampabile.

```
 vista laterale (rampa a θ=35°, uscita a φ=6°; non in scala)

   [A1 imbuto + A5 finestra]         fiancata S1 + S1b (x2, tacche a passo 60 lungo la pendenza)
          \  /  (G5)                    |     S2 traverse: una a monte, una sotto ogni giunto, una a valle
   B1i ─┴──────┐┌──── B1 ────┐           |
   tratto 120  ││ tratto 120 │\          |
   (con invito)└┴────────────┘ \_ G3     |  G1/tegola = giunto tra tratti (fessura coperta, gradino 0,3 in discesa)
        G1                      \  C1 (r0 o r3) + C2 -> uscita φ, poggia su S4 e finisce sul fermo C3
 ═════════════════════════════════ \_____C3 ════ tavola / tavolo ═══════════════
   [S1 piede a L + S3 tiranti]                          [S1 piede a L + S3 tiranti]

 sezione del tratto B1 (visto dall'alto in basso):
   parete B2 (h45) | piano | guida B3 (h16) <- canale 38 -> guida B3 | piano | parete B2
   |<--------------------------- 120 (+ pilastri G1 esterni alle pareti) ---------------------->|
```

**Famiglie e codici** (si mantengono A/B/C; codici nuovi in **grassetto**):

| Famiglia | Codici | Note |
|---|---|---|
| A imbuto | `A1` corpo unico, `A5` finestra di uscita (3 versioni) | `A3` e `A6` del cartone non esistono più: le pareti sono un pezzo solo; la finestra `A5` si cala dall'alto in due scanalature (§3) |
| B rampa | `B1` tratto da 120, `B1h` da 60, **`B1i`** primo tratto con invito svasato; `B2` pareti e `B3` guide **integrate** nel tratto | `B4` e `B5` abbandonati (campagne 2026-11-21 e 2026-11-22: senza B5 si va meglio) |
| C uscita | `C1` piano (versioni **`C1-r0`** spigolo e **`C1-r3`** raggio 3 mm), `C2` guide (35/45/60 e canale), **`C3`** fermo | `C1` porta il giunto G3 con la rampa |
| **S** supporto | **`S1`** fiancata bassa, **`S1b`** fiancata alta, **`S2`** traverse, **`S3`** tiranti, **`S4`** blocchi di pendenza dell'uscita | una coppia `S1`+`S1b` per angolo |
| **G** giunti | `G1` tegola + ritenuta tra tratti, `G3` rampa→`C1`, `G4` `C2` su `C1`, `G5` appoggio imbuto/traversa, `G6` fiancata–tirante/prolungamento | §4 |
| **K** kit | **`K1`** piano inclinabile e provini di piano, **`K2`** appoggio a lama, **`K3`** scala dei giochi, **`K4`** provino dei giunti | stampare per primo |
| **R** (opzionale) | `R` raccordo a raggio ≥ 10, `Rw`, `Rg` | **non** nell'assieme di partenza, solo confronto (§4) |

**Scelte principali e perché.**

1. **Tratti stampati «in uso»: piano in alto, pareti e guide che salgono.** Una U aperta verso l'alto
   non ha sbalzi e dà pareti integrate: niente spine, niente fori da montare. Il prezzo: la
   larghezza del canale è fissata dal tratto (38). Per 34 o 30 si stampa un altro tratto.
2. **Tratti da 120 e 60 mm.** Rampa 180 = 120+60, 240 = 120+120, 300 = 2×120+60: i valori sono
   multipli di 60. Un tratto da 120×120 entra nel piatto con margine e, se si rovina, si ristampa
   un solo tratto (≈ 14 h) e non 240 mm.
3. **Giunto rampa→uscita a spigolo o a raggio piccolo, come versione di `C1`.** La simulazione non
   giustifica il raccordo grande: il raggio ≥ 10 mm peggiora. Il raccordo da 3 mm
   (deflessione 29°: l'arco copre solo ≈ 1,6 mm) è un dettaglio di bordo di `C1`, non una parte a
   sé; stampato in uso senza difficoltà. Il confronto spigolo/R 3 non è conclusivo (43 lanci): per
   questo le due versioni di `C1` sono entrambe da stampare e provare.
4. **Piano di scorrimento = faccia superiore, con l'ironing** (finitura da scegliere con il kit,
   §6). L'alternativa «faccia sul vetro» è la più liscia ma costringe a ricavare tutti i
   particolari sul retro: si adotta solo se il kit la premia nettamente (decisione 2).
5. **Supporto a due fiancate** (una coppia per angolo) con tacche a passo 60 mm lungo la
   pendenza: ogni tratto da 60/120 ha i due appoggi su tacche. Il piano d'uscita ha a monte la
   traversa del giunto e a valle un blocco `S4` che ne fissa la pendenza.

### Come si cambiano i parametri senza ristampare tutto

| Parametro | Si cambia ristampando | Nota |
|---|---|---|
| Pendenza uscita 0/3/6° | solo il blocco `S4` (7–20 g) | l'angolo si fa con l'altezza dell'appoggio a valle; `C1` resta la stessa |
| Giunto rampa→uscita | solo `C1` (`C1-r0` o `C1-r3`) | la rampa non cambia |
| Inclinazione 30/35/40° | una coppia di fiancate `S1`+`S1b` | le tacche a passo 60 valgono per θ fisso: un angolo = una coppia (≈ 140 g, 11 h per fiancata) |
| Lunghezza rampa 180–300 | niente: tratti `B1`/`B1h` in più o in meno, con una traversa `S2` in più o in meno | le tacche a passo 60 seguono i tratti; sopra 240 le fiancate vanno estese |
| Guide `C2` 35/45/60 e canale | solo `C2` (stesso incastro) | la guida stretta ha la parete più spessa verso il canale |
| Base con feltro o nuda | niente stampa: cambia il pezzo | l'attrito si misura col kit |
| Apertura imbuto | `A5` (50/55/60): **mai sotto 50** | finestre fisse |
| Fermo in fondo | `C3` su tacche a distanza regolabile | |

## 3. Tabella delle parti (assieme di partenza: 35°, uscita 6°, rampa 240, canale 38, C2 45)

Stime di massa e tempo **grezze, ±30%**: massa = 1,24 g/cm³ × volume estruso (volume pieno ×
frazione: piani da 4 mm ≈ 0,6–0,7 per pelli da 1 mm + riempimento 20%, pareti ≤ 2,4 mm ≈ 1);
ore = volume estruso ÷ portata media (≈ 2 mm³/s con strato 0,15 mm, 3 mm³/s con 0,2 mm,
≈ 1 mm³/s con 0,1 mm) + 12 min per parte; per i tratti con ironing si aggiungono ≈ 2 h. Il
riferimento resta la stima di Cura. Le dimensioni sono approssimate: quelle definitive le fissa il
generatore. Spessori: 2,4 mm (guide, pareti), 1,6 mm (imbuto), piani 4 mm (`C1` 6 mm). **g e h sono
per singola parte**; il totale usa le quantità. Ogni parte sta entro 180×180×180 mm
nell'orientamento di stampa (da verificare in Cura con brim e fermagli).

| Cod. | Nome | Q.tà | Ingombro (mm) | Orientamento di stampa | Superficie di scorrimento e finitura | Giunzioni | g | h | Varianti |
|---|---|---:|---|---|---|---|---:|---:|---|
| `A1` | Imbuto, corpo unico | 1 | ≈ 160×110×90 (orecchie incluse; da verificare ≤ 180) | bocca in alto, uscita sul vetro; pareti a 24° dalla verticale (sbalzo < 45°) | interno non critico | orecchie su tacche di `S1`; **due scanalature verticali aperte verso l'alto per `A5`** (nessun ponte) | 75 | 6 | altezza e uscita da `CONFIG` |
| `A5` | Finestra di uscita | 3 | ≈ 70×50×3 | piatta | bordi smussati 0,5 | si cala dall'alto nelle scanalature di `A1` (gioco 0,3) | 10 | 1 | `A5-50`, `-55`, `-60`; **mai sotto 50** |
| `B1` | Tratto di rampa 120 | 1 | ≈ 154×122×45 (pilastri G1 esterni, vedi sotto) | **in uso**: piano in alto, pareti in su | piano 4 mm, 1 strato a vista stirato; righe del top **perpendicolari** al moto (ironing parallelo, §5) | G1: tegola a valle (sede) e linguetta a monte; ritenuta con coda **fissa** a sinistra e **ad asola** a destra | 103 | 14 | `B1-w34`, `B1-w30` (canale) |
| `B1i` | Primo tratto con invito svasato | 1 | come `B1` | come `B1` | guide `B3` ad angolo di 45° sui primi ≈ 30 mm per imboccare il canale da 38 dall'uscita dell'imbuto (60) | come `B1` | 105 | 14 | **non simulato** |
| `B1h` | Tratto di rampa 60 | 0–1 | ≈ 154×62×45 | come `B1` | come `B1` | G1 | 52 | 7 | |
| `C1` | Piano d'uscita | 1 | ≈ 60×110×6 | in uso, piano in alto | piano stirato come `B1`; senza fessure nel piano | **G3**: sede di appoggio dello spigolo di valle dell'ultimo tratto (0,3 mm sotto); scanalature a L per i piedi di `C2` (coperte dalle guide) | 38 | 5 | `C1-r0` (spigolo vivo), `C1-r3` (raggio 3 mm sul bordo di monte) |
| `C2` | Guide d'uscita | 2 | 110×60×8 (45 alta + piede) | **di fianco**: faccia di contatto sul vetro (liscia), piede a L; **skirt, non brim**, sul lato di contatto | faccia sul vetro, bordi smussati 0,4 | piede a L nella scanalatura di `C1` (G4) | 15 | 1,3 | altezza `35/45/60`, canale `38/34/30` |
| `C3` | Fermo di fondo | 1 | ≈ 60×20×30 | piatto | paraurti con feltro o gomma (ipotesi) | su tacche di `C1`, distanza regolabile | 10 | 1 | |
| `S1` | Fiancata bassa | 2 | ≤ 180×150×6 + piede a L largo (60) | **sdraiata**; piede a L dal vetro; alleggerita a traliccio (ponti verificati dal generatore) | n/d | tacche a passo 60 lungo la pendenza; attacco `S1b` e `S3` | 90 | 7 | una coppia per angolo 30/35/40° |
| `S1b` | Fiancata alta (prolungamento) | 2 | ≤ 180×140×6 | sdraiata | n/d | coda di rondine (G6) su `S1`; tacche | 60 | 5 | **sempre necessaria** con 35° e rampa 240 (salita ≈ 138 mm più l'imbuto) |
| `S2` | Traversa della rampa | 3 | 140×16×16 | sdraiata (spigolo 45°) | n/d | teste quadre nelle tacche; **una a monte, una sotto ogni giunto, una a valle** | 20 | 1,7 | |
| `S3` | Tirante | 4 | 100×16×6 | piatto | n/d | coda di rondine sulle fiancate (G6); **due per coppia: uno al piede e uno a metà** | 10 | 1 | |
| `S4` | Blocco di pendenza uscita | 1 (3 versioni) | ≈ 60×110×(11–25) | piatto | n/d | appoggio a valle di `C1` | 7–20 | 1–2 | `S4-0`, `S4-3`, `S4-6` |
| `K1a-c` | Piano inclinabile (base, arco graduato, piano portaprovini) | 1 | 160×110×30; arco 150×115×4 | piatto; arco sdraiato | n/d | cerniera a perno | 76 | 9 | |
| `K1p` | Provini di piano **da 4 mm** (come il piano vero) | 5 | 80×120×4 | in uso (5 finiture, §6) | **le finiture da confrontare** `P1…P5` | alloggiano in `K1c` | ≈ 31 (P5 ≈ 25) | ≈ 4 | |
| `K2a-b` | Appoggio a lama e regolo | 1 | 120×40×22; 150×25×3 | lama con il filo in alto | n/d | | 45 | 4 | |
| `K3` | Scala dei giochi (spine, **fessure per piastre scorrevoli, code, piedi a L, tacche**) | 1 | ≤ 160×60×8 | **nelle orientazioni reali** di ogni elemento | n/d | giochi 0,1–0,5 a passo 0,05 | 30 | 3 | |
| `K4` | Provino dei giunti, **tre monconi** da 60 appoggiati come in uso | 1 | 3×60×60×45 | come `B1` | tegola, gradino 0,3, ritenuta fissa/asola, feltro sfilacciato | G1 | 33 | 4 | |

**Pilastri G1 e larghezza.** Il perno a coda di rondine (≈ 12×12 mm) in pareti da 2,4 mm richiede
un pilastro di ≈ 17×17 mm con almeno 1,6 mm di materiale attorno alla sede; i pilastri stanno
**all'esterno** delle pareti (non sporgono nel canale). La larghezza in pianta del tratto sale a ≈ 154
mm (valore indicativo, da fissare nel generatore; entra nel limite di 180). Le fiancate si
distanziano di conseguenza.

**Totale assieme di partenza** (senza kit, con `S1b`, tre `S2`, quattro `S3`, `C3`, un `S4`, tre
`A5`, due tratti da 120 di cui il primo `B1i`): ≈ **0,8 kg** e ≈ **75 ore** (±30%). Il **kit**
(`K1` a–c + 5 provini da 4 mm, `K2`, `K3` esteso, `K4` a tre tratti) ≈ **0,33 kg** e ≈ **38 ore**
(in tre notti). Ogni `C1` alternativa ≈ 40 g e 5 h; ogni coppia di fiancate per un altro angolo
≈ 300 g e ≈ 24 h. Sono stime, non misure. **Montaggio e smontaggio**: non stimato (≈ 20 parti e 6
giunti): da cronometrare alla prima prova.

La rampa da 240 **non** si stampa in diagonale (la ricerca dice che al limite entrerebbe, ma i
tratti da 120 sono più prudenti: warping, una sola parte da ristampare).

## 4. Giunzioni, tolleranze, regole anti-gradino

### Giunzioni (tutte senza colla e senza viti)

| Cod. | Dove | Principio | Perché |
|---|---|---|---|
| G1 | tratto–tratto | **tegola**: linguetta del tratto a monte che poggia sopra una sede del tratto a valle (la quota relativa la dà il contatto, non l'errore di stampa); **ritenuta**: una coda di rondine verticale **fissa** a sinistra e una **ad asola** a destra (gioco trasversale ≈ 0,6), così il giunto non è iperstatico e il ritiro del PLA non lo incastra; il tratto a valle si cala **dall'alto** | la fessura longitudinale (la coda sola la aprirebbe di oltre 1 mm) è coperta dalla linguetta; sbalzo inferiore della linguetta a ≤ 45° |
| G2 | — | (riservato) | |
| G3 | tratto finale–`C1` | lo spigolo di valle dell'ultimo tratto appoggia su una sede di `C1` e sporge **0,3 mm sopra** il piano di `C1`; il dettaglio dipende da θ−φ (29° con 35°/6°) e lo fissa il generatore. `C1-r3` ha il bordo di monte raccordato (raggio 3) | niente fessura in vista, nessuno spigolo che sale; **la forma esatta è da disegnare dopo i risultati di K1p e K4** |
| G4 | `C2` su `C1` | piede a L che scorre in una scanalatura nel piano; l'apertura è coperta dalla guida | le guide si cambiano senza attrezzi |
| G5 | imbuto, traversa | appoggio su tacche, nessun serraggio | smontabile per riporla |
| G6 | fiancata–tirante, `S1`–`S1b` | coda di rondine in pianta | |

Le clip a scatto **non** si usano: il PLA è fragile (la ricerca le sconsiglia). Se un giorno servissero,
solo nel piano XY e con deformazione ≤ 1–1,5% (ε = 1,5·t·y/L²).

### Giochi di partenza (per lato)

Valori **di partenza**, da confermare con `K3`/`K4` sulla stessa stampante e con gli stessi
parametri e **nelle stesse orientazioni di stampa delle parti vere** (code, piedi a L, piastre
scorrevoli e tacche hanno orientazioni diverse dalle spine ø4):

| Accoppiamento | Gioco | Uso |
|---|---|---|
| forzato (spine) | **0,2 mm** | spine, se previste |
| rimovibile | **0,3 mm** | G1 (ritenuta), G4, piede a L di `C2`, `A5` |
| scorrevole / lasco | **0,3–0,4 mm** | tacche delle fiancate, asola di G1 |

Fori verticali +0,2 mm sul diametro; fori orizzontali a goccia; smusso 0,3–0,5 mm sui bordi a
contatto col piatto (piede d'elefante). Elementi sottili e spine nel piano XY: tra gli strati il PLA
è più debole. Il gioco di 0,3 mm per lato su una coda con fianchi a 10–15° **non** è un gioco
longitudinale di 0,3: va misurato su `K3`/`K4`; per questo la coda è solo ritenuta e la quota la dà
la tegola. Il **warping** può bloccare un incastro anche con il gioco giusto: provare su `K4`.

### Regole anti-gradino (ipotesi da verificare con `K4`)

1. **Nel verso del moto ogni discontinuità si allontana dal pezzo**: il piano a valle è più basso
   di **0,3 mm** (campo 0,2–0,5), mai più alto. Il gradino di progetto vale su **tutti** i giunti
   (la discesa cumulata, 0,3 mm per giunto, è innocua; «gradino solo sul primo» lascerebbe circa
   metà dei giunti con un gradino in salita, perché l'errore di stampa è ±0,2). La simulazione ha
   `gradino_giunto`: **non ancora esplorato** (provare +0,2, +0,5 e il caso peggiore −0,2 mm).
2. **Riferimento di quota a ogni giunto**: la tegola dà la quota relativa dei due tratti e una
   traversa `S2` sotto ogni giunto li sostiene entrambi; la coda di rondine non porta quota.
3. **Pareti e guide a valle più larghe** di 0,3 mm per lato, con smusso d'invito 0,5 mm a 45° sul
   bordo di monte: ogni giunto allarga il canale di 0,6 mm in totale (due tratti: da 38 a 38,6).
   L'accumulo su tre tratti è un rischio da provare con `K4`.
4. **Nessuna fessura nel piano** di scorrimento (un feltro sfilacciato la aggancia): le sedi stanno
   sotto le pareti, sotto le guide o fuori dal canale. Resta la fessura trasversale del giunto
   (coperta dalla tegola): `K4` serve a vedere se aggancia il feltro.
5. **Allineamento fuori dal piano**: code e ritenute mai sulla faccia di scorrimento.
6. **Tutte le facce di scorrimento nella stessa quota di strato** (multipla dell'altezza di
   strato), stesso primo strato e stesso orientamento di stampa per i tratti.
7. **Cucitura Z** (inizio e fine dei perimetri) sulle pareti esterne, mai sulle pareti di contatto
   del canale.

### Parte opzionale `R`: raccordo curvo di confronto (fuori dall'assieme di partenza)

Il raccordo con raggio ≥ 10 mm peggiora in simulazione; lo si stampa solo come **confronto** e solo
dopo aver risolto i problemi emersi dalla revisione critica, da trattare come precondizioni:

- **Come proseguono le guide `B3` (16 mm) nella curva**: stampato di fianco la lamina sta in piedi
  e le guide sarebbero lamelle orizzontali di 16 mm a sbalzo (sbalzi a 90°, ponti oltre 10 mm:
  **cade la regola «nessun supporto»**). Opzioni: guide `Rg` come pezzo separato a L stampato disteso
  e incastrato nel piano, oppure guide con sezione a 45° (triangolari), che **cambiano il contatto e
  vanno simulate**.
- `Rw` (parete di chiusura) deve coprire **tutta** la curva (non 90 mm su 130); le sedi delle spine
  non vanno nel bordo di una lamina da 4 mm ma nel corpo a L o nelle nervature; spine distese su
  fianco o tondini metallici (le spine di una piastra piatta sono in realtà verticali).
- Giunto G1 su **entrambi** i lati (non solo dal lato della parete) o una traversa a monte.
- **Prima della parte vera** un `R-prova` in scala ridotta (lamina alta 60) per verificare stabilità
  in stampa e guide.
- Tempi realistici con strato 0,1: `R` ≈ 12 h (non 6).

Il codice `R-r{10,20,…}-d{θ−φ}` resta riservato. Finché queste condizioni non sono soddisfatte,
`R` non si stampa.

### Effetto a gradini sulle superfici (orientamento scelto)

Con strato h e superficie inclinata α sull'orizzontale la cuspide è ≈ h·cos α, e i gradini distano
h/tan α. I tratti sono stampati «in uso» con il piano in alto (α ≈ 0 rispetto al piatto): non ci
sono gradini sulla faccia di scorrimento. Il raccordo da 3 mm di `C1-r3` copre ≈ 1,6 mm di profilo
inclinato: l'effetto dei gradini è trascurabile ma da guardare su `C1-r3`. Il raccordo grande
(`R`, opzionale) avrebbe terrazze di salto h dove la curva si appiattisce, ed è il motivo per cui lo
si stamperebbe di fianco.

## 5. Impostazioni di stampa consigliate (Cura, nomi inglesi)

Per le parti con superfici di scorrimento, da tarare con il kit. Stampa **singola estrusione**:
disattivare l'estrusore inutilizzato (altrimenti il piatto è 197 mm), niente supporti.

| Impostazione | Valore | Perché |
|---|---|---|
| Layer Height | 0,15 mm (0,1 solo per parti curve come `R`) | meno gradini |
| Wall Line Count | 4–6 (pareti 1,6–2,4 mm) | urti dei pezzi; spessori multipli di 0,4 |
| Top/Bottom Thickness | 1 mm; piani 4 mm | pelle spessa per l'ironing |
| Top Surface Skin Layers | 1 | strato a vista trattato a parte |
| Top Surface Skin Line Directions | angolo che rende le linee **perpendicolari** al moto con l'ironing, **parallele** senza (controllare nell'anteprima Strati) | CuraEngine stira **perpendicolarmente** alle linee del top |
| Enable Ironing | sì; Iron Only Highest Layer **no** (il piano non è lo strato più alto) | |
| Ironing Line Spacing / Flow / Speed | 0,1 mm / 10% (provare 0%) / 20 mm/s | in letteratura Ra da ≈ 5 a ≈ 1 µm (PLA) |
| Combing Mode | Not in Skin | niente segni sulle facce |
| Z Seam Alignment / Position | sul lato esterno, lontano dalle pareti di contatto | |
| Wall Ordering | outside in | precisione degli incastri |
| Piede d'elefante | **compensato con smussi nel modello** (0,3–0,5 mm sui bordi a contatto col piatto) e **Initial Layer Horizontal Expansion = 0** quando c'è il brim (con il brim il valore non agisce) | evita doppia compensazione |
| Adesione | **brim 3 mm** sulle parti lunghe (tratti, fiancate; angoli arrotondati in pianta); **skirt** sulle parti piccole e su quelle con una faccia a contatto col vetro (`C2`, `P1`), per non lasciare tracce sul bordo di scorrimento; se il brim serve, staccarlo con cautela | warping senza segni sulle facce |
| Hole Horizontal Expansion | +0,1 mm, oppure fori già compensati dal generatore (non compensare due volte) | |
| Materiale | PLA; ugello 195–205 °C, piatto 60 °C, ventola 100% | manuale Ultimaker |
| Velocità | rallentare la parete esterna (≈ 25 mm/s) | liscio e preciso |

Pezzi staccati **a piatto freddo**; vetro pulito (un velo di colla stick sui pezzi lunghi), poi lavare
con acqua le facce che erano a contatto con la colla. Il PLA rammollisce verso i 60 °C: non lasciare
la guida al sole o in auto.

## 6. Ordine di stampa e di prova

Il mondo reale decide: nessuno di questi passi «convalida» il meccanismo. **Il generatore non si
scrive prima dei risultati del kit**: la scelta della finitura (`P1` o `P4`) cambia la struttura di
`B1`, e `B1`, `C1` e `S4` vanno disegnati dopo i risultati di `K1p`.

### Passo 0: kit di misura (≈ 330 g, ≈ 38 h, in tre notti)

Si stampa **per primo**; dà le misure che riducono di più l'incertezza della simulazione.

- **`K1` piano inclinabile.** `K1c` regge un provino `K1p` e ruota su `K1a`; `K1b` è un arco graduato
  0–45°, riga ogni 1° e numeri ogni 5° in rilievo. L'angolo si legge anche con l'inclinometro del
  telefono (tarato a zero) e le due letture si confrontano. Principio: μ = tan θ all'angolo di
  distacco; l'attrito dinamico col colpetto (θ minimo di scorrimento continuo).
- **`K1p`: cinque piastre da 4 mm** (lo spessore vero del piano), stampate come la rampa:

  | Piastra | Faccia | Linee del top |
  |---|---|---|
  | `P1` | lato vetro (stampata a faccia in giù) | n/d |
  | `P2` | top senza ironing | **parallele** al moto |
  | `P3` | top senza ironing | **perpendicolari** al moto |
  | `P4` | top **stirato** (come la rampa) | perpendicolari, passate parallele |
  | `P5` | **parete verticale a perimetri**: stampata in piedi (strati 0,15; cucitura Z come nelle pareti `B2`/`B3`), montata con le righe di strato lungo e attraverso il moto | è la faccia su cui striscia il pezzo coricato contro le guide |

- **Cosa si misura (5–10 ripetizioni, mediana e intervallo):** ogni piastra con (a) pezzo con
  **feltro integro**, (b) **feltro rovinato o riparato** (vedi [riparazione_pezzi.md](riparazione_pezzi.md)),
  (c) **plastica nuda**; pezzi piombati e spiombati. **Sia in piedi sia coricato** sul fianco: dire
  se il pezzo coricato **scivola o rotola** (la distinzione si annota; `K1` misura la base, il
  coricato strisciano o rotolano sul corpo). Errore tipico: ±0,5° a 20° dà ±0,01 su μ. I pezzi
  alti e spiombati possono **ribaltarsi** prima di scivolare (se μ > r/h_G): annotare il caso. Tempo
  di sosta prima di ogni prova uguale (es. 5 s), vetro/piastra puliti, rodaggio scartato.
- **Anche** (opzionale, 5 minuti): rimbalzo, lasciando cadere il pezzo da 10–20 cm su `P4` e sul
  cartone con un righello nel video: e = √(h_rimbalzo/h_caduta). Il PLA dovrebbe rimbalzare più
  del cartone; non ci sono misure. (La simulazione usa smorzamento 0,5–2: il rimbalzo non è
  validato.)
- **`K2` appoggio a lama.** Il pezzo coricato si appoggia sul filo della lama e si sposta fino
  all'equilibrio; con il regolo `K2b` si legge la distanza del baricentro dalla base, con ±1 mm di
  incertezza **da verificare**: il filo stampato con ugello 0,4 ha raggio ≈ 0,2 mm e rugosità di
  strato; **calibrare K2 con un oggetto di baricentro noto** (es. un righello o un cilindro uniforme)
  prima di usarlo. Insieme alla bilancia dà peso e baricentro (colonne `peso_g` e `baricentro_mm`
  già presenti in `dati/misure_pezzi_torneo.csv`, `stato` = `misurato`).
- **`K3` scala dei giochi** (stampare con le parti vere, **nelle orientazioni reali**): spine ø4 in
  fori da ø4,2 a ø5,0, **fessure per piastre scorrevoli** (gioco 0,1–0,5 a passo 0,05), code di
  rondine, piedi a L, tacche. Si sceglie il gioco che permette l'inserimento a mano e non lascia
  gioco visibile.
- **`K4` provino dei giunti**: **tre** monconi da 60 appoggiati come in uso (non sul tavolo), con
  tegola, gradino a valle (0 / 0,3 / 0,5 mm), ritenuta fissa/asola, e un cordone di feltro
  sfilacciato per vedere se si aggancia nella fessura. Si misura il gradino con riga e spessimetro
  e la planarità dopo il montaggio.

I valori misurati (μ feltro–PLA, μ plastica–PLA, baricentro) **sostituiscono** le ipotesi in
simulazione; fino ad allora la simulazione resta un confronto relativo. Se l'attrito misurato è
vicino a 0,5 (o ≥ 0,35), ripetere la simulazione con quei valori **prima** di stampare le parti
vere, e valutare un piano d'uscita più ripido.

### Passo 1: uscita (parti critiche)

`C1-r0` e `C1-r3`, `C2 45`, `C3` e i blocchi `S4-0/3/6`, provati con un solo tratto `B1i` appoggiato
a mano sul giunto G3, perché il passaggio sullo spigolo è l'effetto da verificare. Osservare:
(1) il pezzo passa la giunzione senza fermarsi o picchiare (e dove si ferma se non passa); (2) G3
non ha gradino in salita; (3) rimbalzo; (4) **un pezzo fermo sull'uscita ostruisce il successivo?**
Regola di prova: **un pezzo alla volta**, aspettare l'arrivo prima del successivo.

### Passo 2: rampa

Due tratti (`B1i` + `B1`, 120 mm l'uno), `S1`+`S1b`×2 per 35°, tre `S2`, quattro `S3`. Verificare:
(1) tegola, ritenuta e planarità; (2) l'angolo reale (inclinometro); (3) la **stabilità sul
tavolo** (spinta laterale a mano; il generatore controlla il ribaltamento: fiancata alta ≈ 190 mm
con piede da 60 mm); (4) lo smontaggio per riporla a mano. Poi lunghezze 180–300 solo dopo la
campagna di simulazione; 300 e 360 non sono provate.

### Passo 3: imbuto

`A1` con `A5-50/55/60`. Verificare: pezzi uno alla volta (mai meno di 50 mm liberi: il re non si
blocca), il re (base ⌀36 circa) passa nell'uscita, l'invito di `B1i` imbocca bene il canale.

### Cosa registrare e dove

`dati/prove_guida.csv` (colonne attuali: `data, sessione, pezzo, orientamento, inclinazione_gradi,
canale_mm, guida_ingresso_mm, guida_uscita_mm, apertura_paratia_mm, lanci, in_piedi, coricato,
incastrato, fuori_guida, note`). **Colonne nuove proposte**, in coda per non rompere le righe
esistenti (e per `dati/verifica_dati.py`, da aggiornare):

| Colonna | Valori |
|---|---|
| `materiale` | `cartone` / `pla` |
| `base_pezzo` | `feltro_integro` / `feltro_riparato` / `feltro_rovinato` / `plastica_nuda` |
| `zavorra` | `piombato` / `spiombato` |
| `raggio_raccordo_mm` | 0 / 3 (≥ 10 solo per il confronto opzionale) |
| `pendenza_uscita_gradi` | 0–6 (o più, se provata) |
| `lunghezza_rampa_mm` | 180–300 |
| `altezza_C2_mm` | 35–60 |
| `gradino_giunto_mm` | mm, + = a valle più basso |
| `finitura_piano` | `vetro` / `top_par` / `top_perp` / `top_stirato` / `parete_verticale` |
| `in_piedi_e_in_fondo` | numero: in piedi **e** arrivato vicino al fermo (metrica primaria) |
| `bloccati_dove` | rampa / giunto / uscita |
| `versione_parti` | etichetta del lotto STL |

L'attrito misurato col kit va in un file **nuovo** `dati/misure_attrito.csv` (non in
`prove_guida.csv`): `data, piastra, base_pezzo, pezzo, posizione_pezzo (in_piedi/coricato),
moto (scivola/rotola), ripetizione, angolo_distacco_gradi, angolo_scorrimento_gradi,
tempo_sosta_s, stato, fonte, note`, con `stato` = `misurato`.

## 7. Generatore `genera_stl.py` (proposta)

- **Solo libreria standard Python** (3.9+), come `genera_svg.py`: `struct` per STL binario,
  `math`. Mesh **chiuse** (ogni spigolo condiviso da due triangoli, orientamento coerente).
- **`CONFIG` unica fonte di verità, condivisa con la simulazione.** Oggi la simulazione legge
  `CONFIG` da `genera_svg.py` e ha i propri parametri in `STAMPA` (`modello.py`: raggio
  raccordo, pendenza uscita, spessore parete, gradino giunto, …). Proposta: un file
  **`config_guida.py`** nella radice (`CONFIG` + `STAMPA`), letto da `genera_stl.py` e da
  `simulazione/modello.py`. `genera_svg.py` **non si tocca** (resta storico). Il passaggio modifica
  `modello.py`/`simula.py`: in una PR a parte (decisione 8).
- **Primitive**: prisma con fori (triangolazione di poligoni con fori), sweep di un profilo lungo
  archi, **unione di gusci chiusi che si sovrappongono** (Cura li fonde). Limite dichiarato: senza
  operazioni booleane complete le forme sono 2,5D (estruse) o archi; le sedi di G1/G3/G4 e la
  tegola sono di quel tipo. Se servissero booleane vere, la strada è una dipendenza **opzionale** in
  un ambiente virtuale come in `simulazione/` (decisione 7).
- **Anteprime** in SVG (proiezioni ortografiche e prospettica semplice, calcolate dallo script):
  sbalzi in rosso, spessori minimi in giallo; la CI le rasterizza come oggi.
- **Output** in `stl/` (non versionato, aggiunto a `.gitignore`), un file per parte più
  `stl/MANIFESTO.csv` (codice, ingombro, g, h stimati) e l'etichetta di versione.
- **Auto-verifica** (exit ≠ 0 se fallisce):
  1. ogni guscio è chiuso (spigoli doppi con orientamento opposto, volume > 0);
  2. ingombro ≤ 180×180×180 mm nell'orientamento di stampa dichiarato (con brim);
  3. spessori minimi: ≥ 1,6 mm sulle pareti da urto e attorno a ogni sede di incastro, ≥ 0,8 mm in
     ogni altro caso (dichiarati dai builder come «lunghezze di controllo», non misurati sulla
     mesh: limite dichiarato);
  4. **sbalzi**: facce rivolte in basso con inclinazione oltre 45° dalla verticale (60° dove
     indicato), esclusi i primi strati e i ponti ≤ 10 mm (compresi i tralicci delle fiancate e la
     linguetta della tegola);
  5. giochi tra le parti che si accoppiano (da `CONFIG`) e interferenze dell'assieme per parti
     incastrate; **ribaltamento delle fiancate** con la rampa;
  6. quote chiave coerenti con `CONFIG` (canale, gradino a valle, altezze di strato multiple).
- **CI** (`verify.yml`): `python3 genera_stl.py`, rasterizzazione delle anteprime, artifact
  `stl` e `anteprime-stl`. Il generatore SVG resta eseguito come test di regressione finché serve.
  Il revisore guarda le anteprime; **nessuna** conferma del funzionamento senza stampa e prova.

**Cosa cambierebbe in AGENTS.md e README** (non si fa in questo passo): AGENTS.md: il deliverable
diventa «parti stampabili in STL, da un unico generatore»; la regola n.5 si aggiorna (decisione
2026-11-22: **PLA stampato**, cartone abbandonato); la sezione sul generatore elenca
`genera_stl.py` e `config_guida.py`; `genera_svg.py` diventa **storico**. README: il principio
di funzionamento (A/B/C) resta, il capitolo sulle sagome A4 e l'assemblaggio con nastro diventano
storici e si aggiunge il capitolo «Guida stampata»; i codici B4/B5/B6 e A3/A6 non esistono più.

## 8. Decisioni aperte per l'utente

1. **Print core**: risolto il 2026-11-22, sono due AA 0.4 (PLA con i profili standard).
2. **Finitura del piano**: si parte dal piano **in alto con ironing** (`P4`); la faccia sul vetro
   (`P1`) si adotta solo se il kit la premia nettamente, perché sposterebbe tutti i particolari sul
   retro dei tratti. Va bene?
3. **Giunto rampa→uscita e pendenza**: confermate che l'assieme di partenza usa `C1-r0` e `C1-r3`
   (spigolo e raggio 3) e i blocchi `S4-0/3/6`, e che il **raccordo curvo `R` non si stampa**
   (solo come confronto, a precondizioni risolte)? È la conseguenza della simulazione.
4. **Inclinazione e fiancate**: partire con una sola coppia a 35° (consigliato) o stampare subito
   anche 30° e/o 40° (40° non è mai stato simulato)? Ogni coppia ≈ 24 h.
5. **Larghezza del canale**: fissa a 38 nel tratto (34 e 30 = tratti diversi), oppure servono
   davvero 34/30 anche per i pezzi piccoli? Gli inserti con sedi aperte nel piano sono sconsigliati.
6. **Lunghezza della rampa**: confermate che si indica come numero di tratti (180/240/300) e che la
   curva/giunto d'uscita non conta nei 240 mm.
7. **Larghezza 120 e pareti B2 da 45**: restano come nella simulazione (contengono un re coricato
   di 95 mm) o si riducono? Ridurre taglia peso e ore ma cambia la simulazione. Nota: con i pilastri
   G1 la larghezza in pianta sale a ≈ 154 mm.
8. **Libreria esterna per le booleane** (`manifold3d` o simili) in un ambiente virtuale, se la sola
   libreria standard non basta per tegola e sedi di incastro: da decidere dopo il primo prototipo
   del generatore.
9. **CONFIG condiviso**: spostare `CONFIG`+`STAMPA` in `config_guida.py`, letto anche dalla
   simulazione (modifica a `modello.py`/`simula.py`, PR separata)?
10. **Pezzi del set da sacrificare per il kit**: almeno uno con feltro integro, uno con feltro
    riparato e uno a plastica nuda, piombati e spiombati (vedi [riparazione_pezzi.md](riparazione_pezzi.md)).
11. **Parti non simulate**: l'invito `B1i`, il fermo `C3` e il gradino al giunto (+0,2 / +0,5 / −0,2)
    non sono nella simulazione. Si simulano prima di stamparle, o si provano direttamente?
12. **Rischi da provare** (non sono decisioni): fessura/tegola di G1 con feltro sfilacciato;
    accumulo del gioco su tre tratti; rimbalzo del PLA rispetto al cartone; attrito vero del feltro sul
    PLA (nessun dato affidabile in letteratura); stabilità al ribaltamento delle fiancate.

## Fonti e punti incerti

Ricerca del 2026-11-22 (manuale Ultimaker 3, definizioni Cura, schede e articoli di progettazione
FDM) e campagna di simulazione sul PLA (registro in
[`simulazione/varianti/2026-11-22_pla-raccordo.md`](../simulazione/varianti/2026-11-22_pla-raccordo.md),
numeri verificati su semi indipendenti). Incerti, da misurare: **tutti gli attriti** (feltro–PLA:
nessun dato, panno da biliardo su bilia ≈ 0,2 come solo analogo; le coppie 0,20/0,30 e 0,35/0,50
sono ipotesi di lavoro), restituzione del PLA, ripetibilità dei giunti in PLA (nessuno studio
trovato), valore esatto del piatto utile con brim e fermagli (stima ±5 mm), giochi (valori di
partenza, da confermare con `K3`). Nella simulazione lo spigolo è perfettamente rigido (nessuna
tolleranza di stampa né rugosità degli strati), masse e baricentri sono stime da foto, e i pezzi
spiombati sono un guscio al 40% del volume non misurato. I tempi e le masse sopra sono stime grezze.
