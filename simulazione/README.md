# Simulazione fisica 3D

Banco di prova virtuale: simula con [MuJoCo](https://mujoco.org) i **sei pezzi** (pedone, torre, cavallo, alfiere, regina, re), **piombati e spiombati**, che scendono sulla rampa (modulo B) e arrivano all'uscita (modulo C), per scartare o scegliere varianti **prima** di tagliare cartone o stampare in 3D.

> **Non valida nulla.** Attrito, rimbalzo, peso, baricentro e forme intermedie dei pezzi **non sono misurati**: nel modello sono ipotesi. I risultati sono tendenze da confermare con prove fisiche, da annotare in `../dati/prove_guida.csv`.

## Installazione (una volta)

```bash
cd guida-gravitazionale-pezzi
python3 -m venv simulazione/.venv
simulazione/.venv/bin/pip install --only-binary=:all: -r simulazione/requirements.txt
```

Con Python 3.9 su Mac Intel l'ultima versione di MuJoCo con pacchetto pronto è la 3.3.0 (fissata in `requirements.txt`).

## Uso

```bash
simulazione/.venv/bin/python simulazione/simula.py              # guida attuale, 6 pezzi × 2 masse, griglia completa (~4 min)
simulazione/.venv/bin/python simulazione/simula.py --rapido     # una variante, prova veloce (~5 s)
simulazione/.venv/bin/python simulazione/simula.py --senza-b5 --soglia 0 --uscita simulazione/risultati/senza_b5
simulazione/.venv/bin/python simulazione/simula.py --pezzi pedone,re --inclinazioni 20,25 --canali 38 \
    --override simulazione/varianti/esempio_b5_alta.json --uscita simulazione/risultati/prova
simulazione/.venv/bin/python simulazione/visualizza.py          # risultati/visualizzatore.html (vista 3D dei lanci del pedone)
```

Opzioni: `--pezzi`, `--masse` (`piombato,spiombato`), `--inclinazioni`, `--canali`, `--attriti`, `--soglia`, `--senza-b5`, `--casuali`, `--semi-offset` (somma un numero ai semi: con 0, il default, si ripetono i lanci delle campagne precedenti; con un altro valore, per esempio 100000, si ottiene un campione **indipendente**, da usare per verificare una variante scelta su altri semi), `--uscita`, e `--override FILE.json`: valori di `CONFIG` sovrascritti **in memoria** (JSON annidato come `CONFIG`; chiavi sconosciute = errore). `genera_svg.py` non viene toccato.

### Guida stampata in PLA (dal 2026-11-22)

La guida sarà **stampata in 3D in PLA** (il cartone è abbandonato). Il modello ha ora due modi per l'attrito:

| Opzione | Significato |
|---|---|
| `--attriti 0.25,0.4` | **attrito uniforme** (un solo valore per pezzo e guida): modello del cartone, default. Con questa opzione i risultati sono identici a quelli delle campagne precedenti (controllato: 104 lanci su 104 uguali, vedi sotto). |
| `--attriti-pla 0.20/0.30,0.35/0.50` | **modello dei materiali**: coppie *feltro–PLA / plastica–PLA*. Il resto del pezzo ha l'attrito plastica–PLA; la base ha quello del feltro o, se il feltro manca, quello della plastica. |
| `--basi feltro,plastica` | (solo con `--attriti-pla`) stato della base. Le due basi usano gli **stessi semi**: confronto appaiato. |

Il feltro è un disco di `stampa.spessore_feltro` (1 mm) sotto la base; «senza feltro» è la stessa geometria con l'attrito della plastica. In MuJoCo l'attrito di un contatto è il massimo dei due geom, salvo priorità diverse: i geom del pezzo hanno `priority="1"` e nei contatti vale quindi il coefficiente del pezzo (prova numerica su MuJoCo 3.3.0 qui sotto). Nel CSV la colonna `attrito` vale `feltro/plastica` e la colonna `base` dice `feltro`, `plastica` o `uniforme`.

Colonne nuove di `esiti.csv`: `base`, `arriva_fondo` (1 se il pezzo finisce nella zona d'uscita con il punto più a valle a non più di metà base + 5 mm dal fermo, cioè il centro di un pezzo in piedi entro un diametro di base + 5 mm), `distanza_fermo_mm`.

**Metrica primaria: «in piedi e in fondo».** Un pezzo in piedi ma fermo a metà del piano d'uscita (`uscita_in_piedi` con `arriva_fondo` = 0) ostruirebbe il successivo: non conta come riuscito. Il riepilogo mostra per ogni pezzo piombato «in piedi all'uscita / in piedi e in fondo», ordina le varianti per il **minimo di «in piedi e in fondo»** con il suo intervallo al 95%, e per gli spiombati bloccanti riporta la media sui pezzi e il pezzo peggiore. Con attrito scivoloso le due misure quasi coincidono; con attrito aderente (feltro 0,35, plastica 0,50) no: l'uscita a 6° non muove un pezzo con μ ≥ tan 6° = 0,105, che arriva al fermo solo con la velocità presa sulla rampa. **Rumore:** gli intervalli binomiali al 95% sono circa ±10 punti a 103 lanci e ±15 punti a 43 lanci (per p ≈ 50%; il «±5» usato prima era un errore standard). Differenze minori degli intervalli non sono effetti. La classificazione `esito` non è cambiata, tranne che un pezzo fermo **sul raccordo** è `fermo_sulla_rampa` (la zona d'uscita comincia dopo il raccordo). Esito nuovo `instabile`: MuJoCo ha azzerato i dati per instabilità numerica (non è mai comparso nelle campagne registrate).

**Parametri di stampa.** I valori che `CONFIG` non ha stanno in `modello.STAMPA` e si sovrascrivono con la chiave `"stampa"` dello stesso file di override (chiavi sconosciute o di tipo sbagliato = errore):

| Chiave `stampa` | Default | Significato |
|---|---|---|
| `spessore_parete` | 3 | mm: spessore di piani, pareti e guide (PLA: 2,4). Le facce interne, quindi le larghezze del canale, non cambiano. |
| `raggio_raccordo` | 0 | mm: arco tangente tra rampa e uscita C (0 = spigolo vivo). Fatto di parallelepipedi sottili (corde di al più 2° e 2 mm); le guide del canale lo seguono senza interruzioni. |
| `pendenza_uscita` | 0 | gradi verso valle del piano d'uscita C; il fermo resta in fondo all'uscita. |
| `guide_continue` | false | guide B3 fino al raccordo, senza il tratto scoperto di 30 mm della sagoma in cartone. |
| `smorzamento_contatto` | 1 | rapporto di smorzamento del contatto (`solref`): 1 = quasi nessun rimbalzo, 0,5 = un po' di rimbalzo. Ammesso 0,5–2. |
| `spessore_feltro` | 1 | mm: disco sotto la base. |
| `gradino_giunto`, `posizione_giunto` | 0, 120 | mm: gradino al giunto tra due tratti di rampa (+ = tratto a monte più alto) e distanza dall'ingresso. |
| `passo_raccordo` | 2 | gradi e mm massimi di ogni corda del raccordo (solo per controlli di sensibilità). |

All'avvio, con un raccordo, `simula.py` controlla numericamente che lo scostamento dal profilo ideale (rampa + arco + uscita) sia < 0,1 mm, che non ci siano fessure nel fondo e che le guide coprano tutto il raccordo con la faccia interna a ±canale/2; altrimenti si ferma. Il riepilogo riporta lo scostamento reale (0,002–0,003 mm per R 10–20 mm a 30°).


Output nella cartella di uscita (non versionata): `esiti.csv` (un lancio per riga), `riepilogo.md` (**classifica delle varianti** ordinata per il pezzo peggiore, colonna *spiombati bloccanti*, dettaglio per pezzo), `traiettorie.json` (solo pedone piombato, per il visualizzatore), `visualizzatore.html`.

**Limite del visualizzatore.** `traiettorie.json` contiene lanci solo con `--attriti` (attrito uniforme 0,25 o 0,4) e canale 34, perché il visualizzatore conosce solo quelli. Con `--attriti-pla` il file è vuoto (0 lanci) e il visualizzatore non mostra le corse PLA; `simula.py` lo segnala.

## Esplorazione con l'agente

In Claude Code: `/esplora-varianti <obiettivo>` (es. `/esplora-varianti più re in piedi senza bloccare gli spiombati`). Il comando avvia l'agente [`esploratore-varianti`](../.claude/agents/esploratore-varianti.md), che progetta poche varianti, le simula su tutti i pezzi, registra la campagna in [`varianti/`](varianti/) (versionata: obiettivo, comandi, override, risultati, prova fisica proposta) e propone la prossima prova fisica. L'agente non modifica sagome, dati né codice e non fa commit.

## Cosa contiene il modello

| File | Contenuto |
|---|---|
| `modello.py` | geometria della guida letta da `CONFIG` di `genera_svg.py` (B1, B2, B3, B4, B5, soglia, C1, C2) e i sei pezzi del set dell'utente (`set-utente-01` in `dati/`: altezze e basi stimate da foto) |
| `simula.py` | griglia di varianti (default: inclinazione 15/20/25°, canale 30/34/38, attrito 0,25/0,4) × pezzi × masse, 3 partenze del protocollo (README §9) + lanci casuali, classificazione dell'esito, override di `CONFIG` |
| `varianti/` | registro versionato delle campagne di esplorazione e file di override |
| `visualizza.py`, `visualizzatore_modello.html` | pagina 3D (canvas 2D, funziona anche senza WebGL) che rigioca i lanci campione (solo corse con attrito uniforme) |
| `controlli/priorita_attrito.py` | controllo riproducibile della priorità dei geom (quale attrito vale nel contatto) |

Ipotesi principali:
- **Pezzi**: cilindri e sfere (il cavallo ha corpo e testa a parallelepipedi, non simmetrici). Altezza e base dalle foto; le quote verticali dei tratti e le larghezze non fotografate sono ipotesi Staunton.
- **Masse** (solo pezzi in plastica cava, come nel set dell'utente): `piombato` = guscio (plastica 1050 kg/m³ × 40% del volume esterno) + cilindro di piombo nella base; `spiombato` = solo guscio. Risultato: pedone 16 g / 4 g, re 45 g / 13 g; baricentro piombato al 15–21% dell'altezza, spiombato al 33–45%. Tutto da verificare con bilancia e righello.
- **B5**: lastra piana dai 60 mm dell'ingresso ai 22 mm dell'uscita (la freccia dell'arco è ignorata). Soglia: strisciolina alta 3 mm.
- **Fermo** in fondo all'uscita C (nella prova reale: la mano o un blocchetto).

### Controlli fisici del modello PLA (2026-11-22)

Numeri ottenuti con MuJoCo 3.3.0. **Riproducibili dal repo**: il controllo della priorità (punto 1, `controlli/priorita_attrito.py`), il controllo geometrico del raccordo (punto 3, gira a ogni avvio di `simula.py`) e la regressione (punto 5, con i comandi del registro). **Non riproducibili dal repo**: il piano inclinato a 48 casi (punto 2), le misure di stacco e compenetrazione sul raccordo (punto 3) e la prova di rimbalzo (punto 4) sono stati eseguiti con script usa e getta, non versionati: i numeri sono quelli riferiti al momento, da considerare indicativi finché non si riscrivono i controlli.

1. **Priorità dei geom** (cilindro su piano a 20°, μ pezzo 0,2 / piano 1,0): a pari priorità il contatto prende il massimo (1,0, il pezzo resta fermo); con `priority=1` sul pezzo scivola come con μ 0,2 (accelerazione 1,40 contro 1,51 m/s² attesi nella finestra di misura, uguale al caso di controllo con entrambi a 0,2); con μ pezzo 1,0 e piano 0,2 il pezzo resta fermo. Vale quindi il coefficiente del pezzo.
2. **Piano inclinato** (rampa 600 mm, guida a μ 0,9 per provare che conti quello del pezzo; 20°, 25°, 30°; base feltro e plastica; coppie 0,20/0,30 e 0,35/0,50; pedone, torre, re piombati e pedone spiombato = 48 casi): accelerazione misurata contro g(sin θ − μ cos θ) **entro il 5% in 44 casi su 48** (nella maggior parte dei casi entro 0,5%) e pezzo fermo (spostamento < 0,5 mm in 1 s) in tutti i casi con μ ≥ tan θ. I 4 casi fuori sono tutti a 20° e quasi al limite di scivolamento (μ 0,35 contro tan 20° = 0,364: accelerazione attesa 0,13 m/s², cioè μ efficace 0,350–0,364 invece di 0,350) più la torre a μ 0,20 (−5,2%, transitorio). Vicino alla soglia μ ≈ tan θ il modello è quindi sensibile a ±0,01 sul coefficiente: conta quando si interpretano gli angoli di attrito scelti, non cambia le conclusioni.
3. **Raccordo**: lo scostamento massimo dal profilo ideale (rampa + arco + uscita) è 0,002–0,003 mm (R 10–20 mm a 30°), senza fessure nel fondo né interruzioni delle guide; il controllo gira a ogni avvio e blocca la simulazione se supera 0,1 mm. Pezzo in piedi che attraversa il raccordo (pedone, torre, re; 2 attriti; R 0–60 mm): compenetrazione massima 0,02–0,4 mm nei contatti con il raccordo; **stacco massimo dal piano 0,14–1,1 mm con R ≥ 10 mm** (solo con lo spigolo vivo fino a 3,5 mm per la torre e 2,3 mm per il re, per 30–40 ms) e nessuna risalita di energia significativa dopo il raccordo. Con corde più fini (0,25° / 0,25 mm) l'esito di un singolo lancio può cambiare (per esempio torre e re che cadono a μ 0,20): il passaggio del raccordo è sensibile ai dettagli, per cui contano solo le statistiche su molti lanci, non le singole traiettorie.
4. **Rimbalzo**: pedone piombato lasciato cadere da 10 mm sul piano d'uscita: risalita dopo il primo impatto 0,8 mm con smorzamento 1, 1,0 mm con 0,7, 1,8 mm con 0,5, ma 6 mm con 0,45 e 10 mm con 0,4 (e oltre la quota di caduta sotto 0,35: il contatto crea energia). Per questo `smorzamento_contatto` è ammesso solo tra 0,5 e 2.
5. **Regressione**: con `--attriti` (uniforme) e i parametri di stampa ai valori di default, pedone e re, 30°, canale 38, attriti 0,25 e 0,4, senza B5 e soglia, rampa 240 e C2 45, 10 casuali: **104 lanci su 104 identici** (esito, tempo, posizione e orientamento finale) al codice precedente (ripetuta il 2026-11-23 dopo le modifiche a `simula.py`: ancora 104 su 104).

Controllo della fisica: senza B5, il pedone in piedi a 20° con attrito 0,3 accelera a 0,56–0,58 m/s² (atteso g·(sin θ − μ cos θ) = 0,59); con attrito 0,4 (> tan 20°) resta fermo. Servono `multiccd` e `noslip` (in `modello.py`): senza, il pezzo «striscia» in modo irreale.

## Campagna PLA (2026-11-22)

Registro: [`varianti/2026-11-22_pla-raccordo.md`](varianti/2026-11-22_pla-raccordo.md). Guida stampata in PLA, modello dei materiali (feltro/plastica sul PLA), canale 38, senza B5 e senza soglia. Il raccordo ad arco (R ≥ 10 mm) non migliora (anzi, aumenta i bloccanti e riduce i pezzi in piedi); la leva più forte è l'inclinazione. **35° + uscita in discesa di 6° + guide continue** è la variante più promettente in simulazione. Il passaggio rampa→uscita a spigolo vivo o con un raccordo piccolo (R 3 mm) non si distingue nel rumore; l'uscita in discesa (0, 3 o 6°) e il giunto vanno costruiti **intercambiabili**, perché l'ordine dipende dall'attrito non misurato (6° è nettamente meglio con la base di plastica e con attrito aderente, non distinguibile da 0° con attrito scivoloso e feltro).

**Obiettivo non raggiunto**, con la verifica su **semi indipendenti** (103 lanci per pezzo; i numeri della verifica del 2026-11-22 erano ottimistici e usavano la metrica meno severa): minimo dei piombati con feltro **«in piedi e in fondo» 24% con attrito scivoloso e 2% con attrito aderente** (riferimento 40%); con attrito aderente quasi nessun re o regina arriva in piedi al fermo. Bloccanti spiombati: media 2,6–2,8% con attrito scivoloso (per pezzo fino a 6–7%, non distinguibile dal 5%), 5,7% con feltro (re 21%) e 15% senza feltro (re 50%) con attrito aderente. Tutto dipende dall'attrito ipotizzato: va misurato. Nel set dell'utente gli spiombati hanno sempre perso anche il feltro (dato dell'utente, 2026-11-23): per loro vale il caso **senza feltro**, cioè bloccanti 2,8% con attrito scivoloso e 15% (re 50%) con attrito aderente. Dettagli, intervalli al 95% e comandi nel registro.

## Seconda campagna: tutti i pezzi (2026-11-19)

Registro: [`varianti/2026-11-19_tutti-i-pezzi-base.md`](varianti/2026-11-19_tutti-i-pezzi-base.md). Guida attuale: 0% in piedi per **tutti** i pezzi (B5 blocca). Senza B5 e senza soglia, il canale da 38 è l'unico in cui tutti i pezzi passano; migliore minimo 12% (re). L'attrito decide se gli spiombati bloccano la guida.

## Prima campagna (2026-11-16)

Pedone del set dell'utente, 54 varianti × 43 lanci = 2322 lanci per scenario.

- **Guida attuale: 0 pedoni all'uscita.** 44% incastrati sotto `B5` (scende a 22 mm, sotto l'ingombro sia in piedi, 48,5, sia coricato, 27); 45% fermi per attrito (attrito ≥ tan inclinazione); 11% ancora in lento movimento dopo 4 s.
- **Senza B5 e senza soglia** (solo varianti dove il pezzo scivola): zavorrato coricato con base a valle → in piedi 9/12; base a monte → 0/24; casuali zavorrati 194/480 in piedi, di legno 19/480. Il raddrizzamento viene dal **baricentro basso** e dal **cambio di pendenza** rampa → uscita, non da B5.
- **Soglia da 3 mm**: ferma l'88% dei lanci.

Dato che manca e che conta di più: **peso e baricentro** del pedone reale (bilancia da cucina; baricentro bilanciando il pezzo coricato su una matita).
