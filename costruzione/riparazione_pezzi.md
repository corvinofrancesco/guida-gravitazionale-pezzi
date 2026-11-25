# Riparazione dei pezzi: feltro e zavorra

Parentesi aperta su richiesta dell'utente (2026-11-22): nel set molti pezzi hanno il **feltro
della base rotto o mancante** e alcuni sono **spiombati** (senza zavorra). Qui si raccoglie come
ripararli con poco lavoro manuale e che cosa cambia per la guida.

> **Avviso.** Sono indicazioni da provare **prima su un solo pezzo** (meglio un pedone di
> scorta). Colle, solventi e zavorre non sono stati provati sul set dell'utente, di cui non si
> conosce la plastica (ABS? polistirene?). Le masse di zavorra in tabella sono **ipotesi** del
> modello di simulazione, non misure. La riparazione non dice nulla sul meccanismo della guida,
> che resta non validato ([AGENTS.md](../AGENTS.md)).

## In breve

- **Quanto succede** (stima dell'utente, 2026-11-23): i set si usano nei corsi nelle scuole. A
  ogni corso, su due giochi (64 pezzi), circa **un pezzo resta spiombato** (~1,5%); una quota
  maggiore perde **solo il feltro**. Gli spiombati hanno sempre perso anche il feltro. Il danno
  si ripete a ogni corso: conviene un metodo di riparazione rapido e ripetibile (dime stampate,
  dischi tagliati in serie).
- **Prima misura, poi ripara.** Peso di ogni pezzo (bilancia, meglio da 0,1 g), diametro della base
  (striscia di carta, vedi [dati/README.md](../dati/README.md)), foto della base e della cavità.
  Sono anche i dati che mancano alla simulazione: peso, baricentro e attrito della base.
- **Feltro:** un solo tipo per tutti i pezzi riparati, spesso circa 1 mm (feltro di poliestere,
  anche adesivo, oppure panno da biliardo), con il disco **1 mm più piccolo della base**
  (0,5 mm per lato).
- **Colla**, se il feltro non è adesivo: colla a contatto trasparente poliuretanica, a velo
  sottile, provata prima dentro la cavità. **No** a cianoacrilato, colla a caldo, colla vinilica.
- **Pulizia:** a secco e con alcol isopropilico. **No** ad acetone, diluenti, benzina rettificata,
  prodotti agli agrumi.
- **Zavorra:** stesso peso di un pezzo integro dello stesso tipo, **il più in basso possibile**,
  bloccata con resina epossidica e chiusa da un tappo prima del feltro. **Acciaio** (rondelle,
  dadi), non piombo: i pezzi passano per le mani dei bambini nei corsi (§3.6).
- **Stampa in PLA** di anelli di prova, dime a pozzetto e rastrelliera: si dimensionano **dopo**
  aver misurato le basi.
- **Per la guida:** basi tutte uguali, bordo del feltro pulito, attrito feltro–PLA e
  plastica–PLA misurati su un provino.

### Ordine di lavoro

1. Diagnosi: pesa, scuoti e fotografa ogni pezzo (§1.3); rispondi alle domande del §6.
2. Stampa gli anelli di prova e il provino di attrito (§4.1, §5.2). Misura l'attrito
   plastica–PLA **con i pezzi ancora senza feltro**.
3. Stampa le dime e la rastrelliera (§4).
4. Lavora in serie: pulizia (§2.4) → zavorra (§3; la resina indurisce in una notte) →
   feltro (§2.5).
5. Controlli: peso, baricentro, appoggio, attrito feltro–PLA (§2.6, §3.5, §5.2).

## 1. Come sono fatti i pezzi in plastica zavorrati

### 1.1 Struttura tipica

- Guscio di plastica **cavo e aperto sotto**. I rivenditori scrivono quasi sempre solo
  «plastica»; un negozio italiano dichiara **ABS** per i suoi set da torneo
  ([scacco.it](https://scacco.it/en/prod/scacchi-da-torneo-in-plastica-staunton-773-16368)).
- Nella cavità della base c'è la **zavorra**, messa in basso apposta per abbassare il
  baricentro ([Chess House](https://www.chesshouse.com/pages/chess-pieces-guide)): un inserto
  di metallo (piombo o acciaio), a volte pallini.
- La zavorra può essere **incollata**, **pressata** in una sede, **chiusa da un tappo** o da un
  disco di plastica sotto il feltro
  ([forum chess.com](https://www.chess.com/forum/view/chess-equipment/fixing-weighted-chess-sets-with-loose-weights),
  [altro forum](https://www.chess.com/forum/view/chess-equipment/my-weights-are-falling-out)),
  oppure **tenuta solo dal feltro**. In alcuni modelli è inglobata nello stampaggio, proprio
  contro le zavorre che si staccano
  ([Chess House, Bobby Fischer Ultimate](https://www.chesshouse.com/collections/all/products/the-bobby-fischer-ultimate-chess-pieces)).
- Ordine di grandezza: set da torneo in plastica zavorrati da 740 a 980 g, un set feltrato senza
  zavorra dichiarata 460 g ([980 g](https://scacco.it/en/prod/scacchi-da-torneo-in-plastica-staunton-773-16368),
  [950 g](https://www.scacco.it/en/prod/completo-da-torneo-scacchi-doppio-piombo-scacchiera-bianco-verde-13845),
  [740–780 g](https://www.scacco.it/en/prod/scacchi-da-torneo-in-plastica-staunton-777-43802),
  [460 g](https://www.scacco.it/en/prod/scacchi-da-torneo-in-plastica-staunton-772-12343)).
  Ne viene una zavorra media di circa 9–15 g a pezzo: è una stima grossolana, perché i set sono
  diversi.

### 1.2 Perché, quando il feltro si stacca, la zavorra cade

Se la zavorra è libera nella cavità, o la tiene solo il feltro, quando il feltro si rompe nulla
la trattiene: girando il pezzo cade, oppure resta dentro e sbatte
([chess.com, *Fixing chess pieces that rattle*](https://www.chess.com/article/view/fixing-chess-pieces-that-rattle)).
Anche la colla invecchia. Un utente di un forum stima che nei set con più di vent'anni dal 50 al
75% abbia almeno una zavorra libera, ma è la stima di una sola persona
([forum](https://www.chess.com/forum/view/chess-equipment/how-common-are-loose-weights)). Il
feltro dei set economici è spesso sottile, tipo «carta feltro»
([forum](https://www.chess.com/forum/view/chess-equipment/trying-to-select-good-felt-material-for-re-felting)),
e si strappa facilmente. Potrebbe spiegare i feltri rotti del set, ma è un'ipotesi.

**Confermato dall'utente (2026-11-23):** gli spiombati hanno perso anche il feltro. Il contrario
non vale: molti pezzi perdono il feltro e tengono la zavorra. Le zavorre cadute sono state
conservate? Se sì, si rimettono quelle (§3.5).

### 1.3 Diagnosi rapida, pezzo per pezzo

| Che cosa trovi | Stato probabile | Che cosa fare |
|---|---|---|
| Feltro integro, peso come gli altri dello stesso tipo, nessun rumore | integro | niente, solo le misure |
| Feltro rotto o assente, peso come gli integri, nessun rumore | zavorra fissata | solo il feltro (§2) |
| Rumore quando lo scuoti | zavorra libera | fissarla (§3.5), poi il feltro |
| Più leggero degli integri dello stesso tipo e colore | spiombato | zavorra (§3), poi il feltro |
| Base con un incavo e un bordino rialzato | feltro incassato | vedi la nota in fondo al §2.5 |

Per ogni pezzo annota tipo, colore, peso, stato e foto. Per il baricentro, appoggia il pezzo
coricato in equilibrio sul bordo di un righello e misura la distanza dalla base
([dati/README.md](../dati/README.md)). La bilancia da cucina (1 g) basta per scoprire uno
spiombato e per un primo pareggio dei pesi entro ±1 g; tra pezzi uguali le differenze possono
essere di 1–2 g, quindi per pareggiare entro ±0,5 g serve una bilancia da 0,1 g.

## 2. Rifare il feltro

### 2.1 Materiali

| Materiale | Spessore | Pro | Contro |
|---|---|---|---|
| Feltro di poliestere in fogli A4, anche **adesivo** (mercerie, negozi di hobby, online) | ~1 mm | economico; non si sfilaccia al taglio ([esempio](https://www.vaessen-creative.com/it/p/vaessen-creative-feltro-multipack-1mm-a4-assortito-60x-10429-009)); quello adesivo non richiede colla | con l'uso fa peluria; l'adesivo può alzarsi ai bordi sulla plastica liscia (da provare) |
| **Panno da biliardo**, ritagli (negozi di biliardo) | sottile, non dichiarato | lana pettinata a trama fitta, senza pelo ([Simonis](https://www.simoniscloth.com/product/simonis-760/)); consigliato da chi rifà i feltri dei set ([forum](https://www.chess.com/forum/view/chess-equipment/trying-to-select-good-felt-material-for-re-felting)); resistente | va incollato; il bordo tagliato si sfilaccia se la colla non arriva fino al bordo |
| Feltro di lana | 1–3 mm | aspetto pregiato | più caro, fa pallini, spesso più spesso del necessario |
| Dischi pretagliati per scacchi | ~1,6 mm (1/16", [Chess House](https://www.chesshouse.com/a/answers/6411898/How-thick-are-the-pads)) | pronti | diametri in pollici che non coincidono con le basi del set; non li ho trovati in negozi italiani |
| Feltrini per mobili | 3–5 mm ([esempi](https://www.ilprodottomigliore.it/feltrini-per-mobili)) | pretagliati e adesivi | **sconsigliati**: troppo spessi, il pezzo affonda e si inclina; diametri fino a ~30 mm |

**Spessore consigliato: circa 1 mm.** Uno più spesso si comprime di più e può far dondolare il
pezzo; uno molto sottile, tipo carta feltro, si strappa più facilmente. Il colore (verde o nero) non conta per la guida: scegli quello che
preferisci, ma **uno solo**.

### 2.2 Colle: che cosa usare e che cosa evitare

| Colla | Quando | Attenzione |
|---|---|---|
| **Nessuna** (feltro adesivo) | il metodo più rapido | sgrassa la base con alcol isopropilico e premi forte per 30 s; dopo 24 h ricontrolla i bordi e, se si alzano, ripassali con la colla a contatto |
| **Colla a contatto trasparente poliuretanica** (es. Pattex Contact Adesivo Trasparente) | feltro o panno non adesivi | la [scheda tecnica](https://datasheets.tdx.henkel.com/PATTEX-Contact-Transparent-it_IT.pdf) la indica per feltro e plastiche rigide (esclusi PE, PP e PTFE). Si stende a velo sottile su **entrambe** le parti, si aspettano 10–15 min, poi si preme forte: la presa è immediata e non si riposiziona. Contiene solventi e non va sul polistirolo espanso: **provala prima dentro la cavità**; aera la stanza |
| Colla a contatto classica (policloroprene) | in alternativa | la [scheda](https://datasheets.tdx.henkel.com/PATTEX-Contact-it_IT.pdf) cita il feltro ma non elenca la plastica tra i supporti: usala solo dopo una prova |
| Colla spray permanente | molti pezzi, panno in strisce | spruzzala sul feltro, non sul pezzo; un forum la consiglia per i pezzi in plastica ([forum](https://www.chess.com/forum/view/chess-equipment/billiard-felts-for-chess-pieces)); contiene solventi |
| Silicone **neutro** trasparente | quando va fissata anche la zavorra | asciuga in 12–24 h e l'eccesso va tolto; **mai il silicone acetico** (odore di aceto) vicino a piombo o zinco, perché li corrode ([Wacker](https://www.wacker.com/h/en-us/silicone-sealants/wacker-brand/wacker-as---acetoxy-sealant/p/000034015)) |

Da evitare:

- **Cianoacrilato** («super attak»): è molto fluido, impregna il feltro e lo indurisce, e sulla
  plastica scura lascia aloni bianchi (il *blooming*,
  [Permabond](https://permabond.com/how-do-i-prevent-white-powdery-residue-when-using-instant-adhesives/)).
  Chi ripara set riferisce che col tempo questi incollaggi cedono
  ([forum](https://www.chess.com/forum/view/chess-equipment/fixing-weighted-chess-sets-with-loose-weights)).
- **Colla a caldo**: lascia uno strato spesso e irregolare (il pezzo dondola), aderisce poco
  alla plastica liscia e la colla EVA è adatta solo sotto i 60–80 °C
  ([Wikipedia](https://en.wikipedia.org/wiki/Hot-melt_adhesive)).
- **Colla vinilica**: tiene sul legno, poco sulla plastica liscia
  ([forum](https://www.chess.com/forum/view/chess-equipment/billiard-felts-for-chess-pieces)).
- Qualsiasi colla **in eccesso sul bordo**: resta appiccicosa, raccoglie polvere e cambia
  l'attrito nella guida.

### 2.3 Attrezzi per dischi precisi

- **Compasso da taglio** (es. Olfa CMP-1, cerchi da 10 a 150 mm,
  [scheda](https://www.schleiper.com/onlinecatalogue/articles/OLFCMP1--olfa-cmp-1-circle-cutter-diameter-1-to-15cm?lang=en)):
  è il più economico tra gli attrezzi precisi. Imposta il raggio con il righello e prova il primo
  disco sul pezzo. Lascia un forellino al centro. Servono una lama nuova e il tappetino da taglio.
- **Fustelle a tubo** (per pelle e guarnizioni): con un colpo di martello il disco è fatto, ma
  serve una fustella per ogni diametro (26, 30, 30,5, 32,5, 33 e 35 mm con le stime attuali).
  Sopra i 30 mm le fustelle professionali costano molto (es.
  [fustella da 34 mm](https://www.hoffmann-group.com/IT/it/hoi/p/832001-34),
  [set 2–30 mm](https://www.misterworker.com/it/kukko/set-fustelle-con-manico-2-30mm-15-pz/58964.html)
  intorno a 365 €). Convengono solo per molti pezzi; quelle economiche vanno provate.
- La **foratrice per pelle** a pinza fa fori di pochi millimetri: per i dischi non serve.
- **Dima stampata, penna e forbicine curve** (§4.3): il metodo più semplice, ma la precisione
  dipende dalla mano.
- **Nessun disco**: con il metodo B (§2.5) la base stessa del pezzo fa da dima.

### 2.4 Togliere il feltro vecchio e i residui di colla

1. Lavora **un pezzo alla volta**, per non scambiare zavorre, tappi e feltri.
2. Solleva il feltro dal bordo con una spatolina di plastica o con l'unghia. Se usi una lama,
   tienila piatta e non fare leva sullo spigolo della base.
3. Se sotto c'è un **tappo** o un disco di plastica, non forzarlo e fotografalo. In alcuni set
   è fragile ([forum](https://www.chess.com/forum/view/chess-equipment/fixing-weighted-chess-sets-with-loose-weights));
   si può sostituire con uno stampato (§4.5).
4. Togli i residui prima a secco. La colla gommosa si arrotola sfregandola con il polpastrello;
   poi passa la spatolina di plastica o una vecchia tessera.
5. Le colle ad acqua si ammorbidiscono con un panno appena umido e tiepido. Non immergere il
   pezzo: l'eventuale zavorra in acciaio arrugginisce. Gli adesivi a pressione si staccano meglio
   con un po' di calore dell'asciugacapelli, ma il pezzo deve restare appena tiepido al tatto.
6. Come solvente usa **alcol isopropilico** (o etilico) su un cotton fioc, dopo averlo provato
   dentro la cavità. In una tabella di compatibilità ABS e polistirene risultano «buoni» o
   «ottimi» con isopropanolo, «buoni» con etanolo e «scarsi» con acetone ed esano
   ([Health Canada, tabella 3](https://www.canada.ca/en/environment-climate-change/services/canadian-environmental-protection-act-registry/publications/microbeads-toiletries-method-445-0/chapter-2.html)).
7. **Da evitare:** acetone e solvente per unghie, diluente nitro, trielina, benzina rettificata
   e smacchiatori a idrocarburi, prodotti «rimuovi adesivi» agli agrumi (il limonene scioglie il
   polistirene antiurto, [Wikipedia](https://en.wikipedia.org/wiki/Limonene)), carta vetrata grossa.
8. Se dopo la pulizia la superficie è lucida e la colla non attacca, una passata leggera di
   carta fine (grana 400) sulla **sola parte piana** aiuta. Non arrotondare lo spigolo.
9. Sgrassa con alcol isopropilico e lascia asciugare qualche minuto.

### 2.5 Procedura passo passo

**Metodo A: disco pretagliato e dima a pozzetto** (con feltro adesivo, per molti pezzi)

1. Misura il diametro D della base con la striscia di carta: circonferenza ÷ π, circa ±0,3 mm
   ([dati/README.md](../dati/README.md)).
2. Taglia un disco di diametro **D − 1 mm** con il compasso da taglio o con la dima del §4.3.
3. Metti il disco nella tasca della dima (§4.2), lato adesivo in alto, e togli la carta
   protettiva.
4. Infila il pezzo dritto nella dima e premi per 30 s.
5. Estrai il pezzo. Se il disco resta nella dima, spingilo dal foro centrale. Controlla il bordo
   (§2.6).

Con una colla liquida il metodo vale ancora: stendi un velo sottile **solo** sulla base. Ma se la
colla esce sul gradino, il pezzo resta incollato alla dima: in quel caso è meglio il metodo B.

**Metodo B: incolla e rifila** (per pochi pezzi, panno da biliardo o colla)

1. Metti il pezzo capovolto nella rastrelliera (§4.4), con la base orizzontale.
2. Taglia un quadrato di feltro di lato D + 6 mm.
3. Stendi la colla a velo sottile; con la colla a contatto va su base e feltro, poi si aspettano
   10–15 min.
4. Appoggia il feltro e premi forte dal centro verso il bordo, senza far uscire colla.
5. A colla presa, rifila lungo il bordo della base con forbicine curve affilate o con una lama
   nuova, inclinata un poco verso l'interno: il feltro deve restare un filo dentro il bordo di
   plastica. È il metodo descritto da chi rifà i feltri
   ([forum](https://www.chess.com/forum/view/chess-equipment/re-felting-a-chess-set)).

**Base con incavo e bordino** (il feltro stava dentro un incavo): misura diametro e profondità
dell'incavo. Il disco va fatto sul diametro dell'incavo meno 0,5 mm, e il feltro deve
**sporgere** almeno 0,5 mm oltre il bordino, altrimenti il pezzo appoggia sulla plastica e non sul
feltro. In questo caso la dima a pozzetto va ridisegnata sulle foto.

### 2.6 Rifinitura del bordo e controlli

- Guarda il pezzo di profilo su un piano liscio: **nessuna fibra** deve uscire dal bordo di
  plastica. Le fibre si tagliano con le forbicine; la peluria si toglie tamponando con nastro
  adesivo.
- Se il panno si sfilaccia, metti una punta di colla a contatto sul bordo tagliato con uno
  stuzzicadenti.
- Togli la colla uscita dal bordo: quella a contatto, una volta asciutta, si arrotola con il dito.
- Il pezzo **non deve dondolare** su un vetro o su un piano liscio.
- Con il feltro adesivo, ricontrolla i bordi dopo 24 h.
- Annota il peso dopo la riparazione.

## 3. Rimettere la zavorra negli spiombati

### 3.1 Criterio pratico: stesso peso, zavorra in basso

1. Pesa un pezzo **integro** dello stesso tipo, possibilmente dello stesso colore. Meglio la media
   di due o tre pezzi.
2. Pesa lo spiombato senza feltro. La differenza è la zavorra da aggiungere, compresa la resina
   che servirà a fissarla. Il feltro nuovo pesa 0,1–0,3 g (stima per un disco di 26–35 mm
   spesso 1 mm).
3. Ricarica il pezzo fino allo **stesso peso** (±0,5 g con la bilancia da 0,1 g, ±1 g con quella
   da cucina), con la zavorra **il più in basso possibile**, cioè subito sopra il piano della base.
4. Confronta il **baricentro**: la distanza dalla base del punto di equilibrio sul righello deve
   essere quella del pezzo integro, ±2 mm.

Se manca un pezzo integro dello stesso tipo, usa la tabella del §3.2 come primo riferimento,
sapendo che è un'ipotesi.

Riparare è anche l'occasione per misurare peso e baricentro di pezzi integri e spiombati, che oggi
nella simulazione sono ipotesi. Chi li registra in `dati/misure_pezzi_torneo.csv` segue le regole
di [dati/README.md](../dati/README.md) (stato `misurato`, fonte, data).

### 3.2 Quanto potrebbe servire: ipotesi del modello

Il modello di simulazione mette in ogni pezzo piombato un cilindro di piombo (dizionario `PIOMBO`
in [simulazione/modello.py](../simulazione/modello.py)). Le masse corrispondenti e lo stesso peso
in acciaio:

| Pezzo | Base (stima da foto) | Piombo nel modello (⌀ × h) | Volume | **Massa di piombo** | Acciaio, stesso peso: volume | Acciaio a pari ⌀: altezza | Pezzo nel modello: piombato (spiombato) |
|---|---|---|---|---|---|---|---|
| pedone | 27 mm | 15 × 6 mm | 1,06 cm³ | **12,0 g** | 1,53 cm³ | 8,7 mm | 16,2 g (4,2 g) |
| torre | 31,5 mm | 17 × 7 mm | 1,59 cm³ | **18,0 g** | 2,30 cm³ | 10,1 mm | 26,7 g (8,7 g) |
| cavallo | 33,5 mm | 18 × 7 mm | 1,78 cm³ | **20,2 g** | 2,57 cm³ | 10,1 mm | 30,2 g (10,0 g) |
| alfiere | 31 mm | 17 × 7 mm | 1,59 cm³ | **18,0 g** | 2,30 cm³ | 10,1 mm | 25,9 g (7,9 g) |
| regina | 34 mm | 18 × 8 mm | 2,04 cm³ | **23,1 g** | 2,94 cm³ | 11,6 mm | 33,9 g (10,8 g) |
| re | 36 mm | 20 × 9 mm | 2,83 cm³ | **32,1 g** | 4,08 cm³ | 13,0 mm | 45,4 g (13,3 g) |

Calcolo: massa = π · r² · h × 11,34 g/cm³ (piombo); volume d'acciaio = massa ÷ 7,85 g/cm³, cioè
1,44 volte quello del piombo. Il guscio del modello è plastica a 1050 kg/m³ per il 40% del volume
esterno.

**Sono ipotesi, non misure.** Le dimensioni del piombo sono «tipiche di un set in plastica», non
rilevate. Un controllo grossolano: il modello dà 750 g per un set piombato di 32 pezzi (in
commercio 740–980 g, §1.1), quindi una zavorra media di 16,5 g, vicina alla stima del §1.1. Senza
zavorra il modello dà invece 222 g, contro 460 g di un set non zavorrato in commercio: il guscio
del modello potrebbe essere troppo leggero. Lo dirà la bilancia.

### 3.3 Che zavorra usare

| Zavorra | Densità (g/cm³) | Volume per 32 g (re) | Pro | Contro |
|---|---|---|---|---|
| Piombo pieno: piombini da pesca (a oliva, a goccia) | 11,3 | 2,8 cm³ | il più compatto, quindi il baricentro più basso | tossico (§3.6); in casa non va fuso, limato né carteggiato |
| Pallini di piombo (pallini spaccati) in resina | ~6,6 effettiva | ~4,9 cm³ | si dosano a grammi | come sopra; tra i pallini resta circa il 40% di vuoto |
| **Acciaio pieno**: rondelle impilate, dadi zincati | 7,85 | 4,1 cm³ | in ferramenta, economico, non tossico; si dosa bene (rondella M8 ~1,8 g, M10 ~3,6 g; dado M8 ~5 g) | occupa il 44% di volume in più del piombo |
| Sfere d'acciaio (⌀6 0,9 g; ⌀8 2,1 g; ⌀10 4,1 g) | ~4,6 effettiva | ~7 cm³ | facili da trovare (cuscinetti, fionda) | le più voluminose: baricentro più alto |
| Contrappesi adesivi in acciaio per cerchioni: segmenti da 5 g larghi 19 mm, alti 3,8 mm ([Würth](https://eshop.wuerth.de/Steel-adhesive-weight-For-passenger-cars-BAW-FE-ADH-W19X38MM-1000X5G-ROLL-5KG-/083014%20415.sku/en/US/EUR)) | 7,85 | ~4,1 cm³ più il nastro | già adesivi, si dividono a segmenti | entrano solo in cavità larghe almeno ~22 mm (stima) |
| Pasta di tungsteno (pesca, modellismo) | 7,2–10 (dichiarata ~10, [Pinewood Pro](https://pinewoodpro.com/pinewood-derby-tungsten-weights.htm); misurata 7,2–7,4, [Derby Dust](https://www.derbydust.com/shop/tungsten-putty/)) | 3,2–4,5 cm³ | modellabile, non tossica come il piombo | costosa; densità reale incerta |

Note di calcolo: per pallini e sfere versati alla rinfusa ho assunto un riempimento di 0,55–0,6
(stima; in una cavità piccola è più basso). Le masse di rondelle e sfere vengono dalle misure
unificate (ISO 7089) e dalla densità 7,85: vanno controllate sulla bilancia.

**Effetto sul baricentro** (modello, re con 32 g in un foro ⌀20): piombo pieno 13,9 mm dalla
base (15% dell'altezza), acciaio pieno 15,3 mm (16%), pallini di piombo 16,2 mm (17%), sfere
d'acciaio 18,6 mm (20%); lo spiombato sta a 34,1 mm (36%). **Scelta proposta:** acciaio pieno
(rondelle o un dado che entra nella cavità) se c'è spazio; il piombo solo se la cavità è piccola.

Il Regolamento (UE) 2026/2501 vieta di vendere per la pesca piombini fino a 50 g dal
3 dicembre 2029, secondo una sintesi
([ChemRadar](https://chemradar.com/en/news/detail/g4mm6valtiio); non ho potuto leggere il
[testo ufficiale](https://www.boe.es/doue/2026/2501/L00001-00007.pdf)). Oggi i piombini si trovano;
l'acciaio resterà comunque disponibile.

### 3.4 Dove metterla: il più in basso possibile

Durante il lavoro il pezzo è capovolto: quello che versi nella cavità scende verso la testa,
cioè **in alto** nel pezzo dritto. Nel modello, una zavorra messa in alto vale quasi quanto
nessuna zavorra:

| Pezzo | Zavorra subito sopra la base | Stessa zavorra più in alto | Spiombato |
|---|---|---|---|
| pedone (12 g) | baricentro a 7,1 mm (15% dell'altezza) | centrata a 15 mm: 15,3 mm (32%); a 20 mm: 19,0 mm (39%) | 16,1 mm (33%) |
| re (32 g) | 13,9 mm (15%) | centrata a 30 mm: 31,2 mm (33%) | 34,1 mm (36%) |

Come tenerla in basso:

- se la cavità è profonda, prima un **distanziale leggero** (sughero, spugna o il cilindretto
  di PLA del §4.5) che riempie la parte alta, poi la zavorra, poi la resina;
- oppure una **cartuccia** stampata (§4.5): un bicchierino di PLA in cui la zavorra si prepara
  fuori dal pezzo, e il cui fondo diventa il piano della base;
- in ogni caso la zavorra **non deve sporgere** dal piano della base, altrimenti il pezzo dondola.

### 3.5 Procedura

**Zavorra presente ma libera** (il pezzo fa rumore): togli la zavorra e pulisci la cavità.
Rimettila con resina epossidica bicomponente adatta a metallo su plastica
([forum](https://www.chess.com/forum/view/chess-equipment/fixing-weighted-chess-sets-with-loose-weights))
oppure con silicone neutro
([chess.com](https://www.chess.com/article/view/fixing-chess-pieces-that-rattle)). Poi tappo e
feltro. Lo stesso vale per le zavorre cadute che sono state conservate.

**Zavorre cadute: a quale pezzo vanno.** Non serve sapere da quale pezzo è caduta una zavorra,
basta il **tipo** di pezzo (pedone, torre…), e per quello bastano due prove:

1. **Misura**: la zavorra deve entrare nella cavità senza forzare e senza ballare. Le cavità
   crescono con la base (pedone ~27 mm, re ~36 mm di base, stime da foto), quindi si
   smistano provandole negli spiombati dei vari tipi, senza bilancia.
2. **Peso**: per ogni tipo, la zavorra pesa circa quanto la differenza tra un pezzo integro e
   uno spiombato dello stesso tipo (meno il feltro, pochi decimi di grammo). Basta pesare un
   integro e uno spiombato per tipo, non tutti i pezzi.

Le zavorre che non trovano posto si mettono da parte; per i pezzi rimasti senza si usa
l'acciaio (tabella sopra).

**Controllo della bilancia** prima di usarla: pesa monete in euro nuove o poco consumate, che
hanno masse nominali note (1 cent 2,30 g · 2 cent 3,06 g · 5 cent 3,92 g · 10 cent 4,10 g ·
20 cent 5,74 g · 50 cent 7,80 g · 1 € 7,50 g · 2 € 8,50 g;
[BCE](https://www.ecb.europa.eu/euro/coins/html/index.it.html)). Se lo scarto supera 0,2 g
anche con monete diverse, la bilancia va ricalibrata o sostituita.

**Spiombato:**

1. Diagnosi e pesata (§3.1). Fotografa la cavità con un righello accanto e misurane diametro e
   profondità con il calibro.
2. Pulisci la cavità con alcol isopropilico.
3. Metti il pezzo capovolto nella rastrelliera (§4.4): l'asse resta verticale e la resina si
   dispone in piano.
4. Se serve, inserisci il distanziale (§3.4).
5. Prepara la zavorra **sulla bilancia**: zavorra più resina stimata uguale alla differenza di
   peso.
6. Versa un po' di resina nella cavità, inserisci la zavorra, poi aggiungi resina fino a 1,5–2 mm
   sotto il piano della base, per lasciare posto al tappo. Anche le resine «rapide» raggiungono la
   piena resistenza solo dopo molte ore: lascia indurire una notte (vedi le istruzioni).
7. Chiudi con un tappo a filo, stampato (§4.5) o ricavato da un disco di plastica, incollato con
   la stessa resina. Si può anche riempire di resina fino a filo, ma la superficie viene meno piana
   di un tappo.
8. Controlla: stesso peso dell'integro, feltro compreso (tolleranze al §3.1); baricentro entro
   ±2 mm; nessun rumore quando lo scuoti; appoggio piano.
9. Rifai il feltro (§2.5).

Da evitare: zavorre sciolte; la colla a caldo come unico fissaggio, perché si ammorbidisce con il
calore e sotto carico cede lentamente ([Wikipedia](https://en.wikipedia.org/wiki/Hot-melt_adhesive)).
Il cianoacrilato è stato usato per annegare pallini di piombo
([forum](https://www.chess.com/forum/view/chess-equipment/weighting-plastic-chess-pieces-with-lead-shot-done)),
ma fa aloni e riempie male: meglio la resina epossidica.

### 3.6 Sicurezza con il piombo

- Usa piombini già fatti. **Non fondere, limare o carteggiare** il piombo in casa: fumi e polveri
  richiedono ventilazione forzata, respiratore e pulizia a umido
  ([HealthyWA](https://www.healthywa.wa.gov.au/Articles/J_M/Lead-exposure-and-fishing-gear)).
- Usa guanti monouso in nitrile e lavora su un vassoio o su carta da buttare. Mentre lavori, niente
  cibo, bevande o sigarette ([HealthyWA](https://www.healthywa.wa.gov.au/Articles/J_M/Lead-exposure-and-fishing-gear)).
- Alla fine lavati mani e viso con acqua e sapone. I gel igienizzanti non tolgono il piombo
  ([Illinois DPH](https://dph.illinois.gov/content/dam/soi/en/web/idph/files/publications/lead-safety-fishermen-041516.pdf)).
- Tieni il piombo e i pezzi aperti lontano da **bambini** e donne in gravidanza: i bambini
  assorbono il piombo molto più degli adulti, fino al 50% nella prima infanzia
  ([UFSP, Svizzera](https://www.bag.admin.ch/it/piombo-tossico-ma-inevitabile)).
- Annegato nella resina e chiuso da tappo e feltro, nell'uso normale il piombo non si tocca. Ma i
  pezzi dell'utente passano per le mani di bambini (corsi nelle scuole) e prima o poi il feltro si
  stacca di nuovo: si usa l'**acciaio**.
- Niente silicone acetico a contatto con il piombo (§2.2).
- Porta avanzi e scarti al centro di raccolta comunale, non nei rifiuti di casa.

## 4. Aiuti da stampare in PLA

Riducono il lavoro manuale a tre gesti: misurare, inserire, premere. Qui ci sono solo le misure
indicative: nessun file STL.

> **Prima di stampare.** Le basi in tabella sono **stime da foto** (±1,5–2 mm,
> `dati/misure_pezzi_torneo.csv`, righe `set-utente-01`): l'errore supera il gioco delle dime
> (circa 0,5 mm). Misura prima ogni tipo di base con la striscia di carta e ricalcola. Poi stampa
> gli anelli di prova (§4.1) per trovare il gioco giusto con la tua stampante: nella stampa a
> filamento i fori vengono di solito un poco più piccoli del disegno.

> **Print core.** Per il PLA UltiMaker prevede il print core **AA**; il BB serve per i supporti
> (PVA, Breakaway) ([UltiMaker](https://support.ultimaker.com/articles/Knowledge/000002903)).
> L'utente monta due AA 0.4: vanno bene (vedi [inventario.md](inventario.md)).

Impostazioni: PLA, strati da 0,2 mm, 3 perimetri, riempimento 20%, pezzi piatti sul piatto e
nessun supporto.

| Pezzo | Base D (stima da foto) | Disco di feltro (D − 1) | Foro della dima (D + g) | Tasca del disco (D − 0,7) | Fessura della rastrelliera (D − 4) |
|---|---|---|---|---|---|
| pedone | 27 | 26 | 27,5 | 26,3 | 23 |
| torre | 31,5 | 30,5 | 32 | 30,8 | 27,5 |
| alfiere | 31 | 30 | 31,5 | 30,3 | 27 |
| cavallo | 33,5 | 32,5 | 34 | 32,8 | 29,5 |
| regina | 34 | 33 | 34,5 | 33,3 | 30 |
| re | 36 | 35 | 36,5 | 35,3 | 32 |

Misure in mm, con gioco g = 0,5 (da correggere con il §4.1) e feltro da 1 mm.

### 4.1 Anelli di prova (gioco g)

Cinque anelli per la base del pedone, con diametro interno D + 0,2, 0,4, 0,6, 0,8 e 1,0 mm,
parete 1,6 mm, altezza 4 mm, numerati da 1 a 5 con tacche sul bordo esterno. Il più stretto in
cui la base entra senza forzare dà g. Il valore vale per tutte le dime stampate con la stessa
stampante, lo stesso PLA e le stesse impostazioni. Si stampano in pochi minuti.

### 4.2 Dima a pozzetto (una per diametro)

Dal basso verso l'alto:

- fondo spesso 2 mm, con un foro passante ⌀6 per spingere fuori il disco e far uscire l'aria;
- tasca del disco ⌀(D − 0,7), profonda 0,8 mm, cioè 0,2 mm meno dello spessore del feltro,
  così il feltro viene premuto;
- foro di centraggio ⌀(D + g), profondo 3 mm, con l'imbocco smussato di 0,5 mm;
- parete di 3 mm, quindi diametro esterno D + g + 6 (per il re circa 42,5 mm) e altezza di circa
  6 mm.

La centratura attesa è entro ±0,4 mm: con il disco più piccolo di 0,5 mm per lato, il feltro non
arriva al bordo. Torre e alfiere possono condividere una dima solo se le basi misurate differiscono
meno di 0,3 mm; altrimenti serve una dima ciascuno. Uso: §2.5, metodo A.

### 4.3 Dima per tracciare (facoltativa)

Disco ⌀(D − 1) spesso 3 mm, con un pomolo centrale ⌀10 × 10 mm. Si appoggia sul feltro, si
traccia il contorno con una penna gel chiara e si taglia con le forbicine curve. Non usarla come
guida per la lama: la lama rovina il PLA.

### 4.4 Rastrelliera a forcella (pezzo capovolto)

- Piastra 180 × 70 × 5 mm con fessure a U aperte su un lato lungo, profonde circa 35 mm, con
  l'imbocco smussato e almeno 12 mm di piastra tra una fessura e l'altra.
- Le fessure sono larghe D − 4 e servono a gruppi: pedone 23; torre e alfiere 27; cavallo e
  regina 29,5; re 32.
- Il pezzo entra di lato e resta appeso per l'orlo della base, con la base in alto e orizzontale.
  Un anello chiuso non andrebbe bene: la testa del cavallo sporge e non passerebbe in un foro
  tondo.
- L'asse resta verticale perché il baricentro sta sotto l'appoggio, anche se nei pezzi piombati
  di poco: per rifilare il feltro, tieni il pezzo con due dita.
- La piastra va sollevata di almeno 100 mm, perché il re è alto 95: bastano due pile di libri,
  oppure due fianchi stampati con una scanalatura per la piastra. Per lavorare più pezzi alla
  volta, aggiungi fessure sull'altro lato lungo o stampa una seconda piastra.
- Serve per togliere il feltro, pulire, versare la resina, incollare con il metodo B e rifilare.
- Controllo: la fessura deve essere più stretta della base ma più larga del tratto del pezzo
  subito sopra la base. Nel modello quel tratto (il «piede») misura 21–28 mm, ma è un'ipotesi
  da verificare sui pezzi.

### 4.5 Tappo, distanziale e cartuccia (dopo le foto della cavità)

- **Tappo:** disco ⌀(cavità − 0,3) spesso 1,2–1,6 mm, con un foro ⌀1,5 per l'aria, incollato
  con la resina a filo del piano della base. Sostituisce anche un tappo originale rotto.
- **Distanziale:** cilindretto leggero (riempimento 10%) che occupa la parte alta della cavità e
  tiene la zavorra in basso.
- **Cartuccia:** bicchierino di diametro esterno (cavità − 0,3), con parete e fondo da 1,2 mm.
  Si riempie fuori dal pezzo, **sulla bilancia**, con rondelle o pallini e resina, poi si incolla
  nella cavità con il fondo a filo della base. Così la zavorra resta in basso per costruzione e il
  piombo non si maneggia dentro il pezzo.

Le misure dipendono dalla cavità: si fissano dopo le foto (domande del §6).

## 5. Effetti sulla guida

### 5.1 Che cosa cambia

- **Il feltro fa l'attrito della base.** Nel meccanismo che la simulazione indica come
  promettente, il re coricato con la base a valle si raddrizza quando **la base frena** sul piano
  d'uscita: è un meccanismo ipotizzato
  ([campagna 2026-11-21](../simulazione/varianti/2026-11-21_re-in-piedi.md)). Lì conta proprio
  l'attrito della base. Nella stessa campagna l'attrito decide anche se gli spiombati bloccano la
  guida: nella variante migliore il re spiombato resta bloccato nel 6% dei lanci con μ 0,25 e
  nel 38% con μ 0,4.
- **Feltro e plastica nuda hanno attriti diversi sul PLA**, ed entrambi non sono misurati. Una
  guida provata con pezzi in parte feltrati e in parte nudi dà risultati mescolati. Il modello per
  il PLA in [simulazione/modello.py](../simulazione/modello.py) distingue già la base con feltro
  da quella in plastica (attriti feltro–PLA e plastica–PLA): servono i valori misurati.
- **Da coricati**, i pezzi scivolano sul guscio di plastica: quell'attrito non cambia con il
  feltro.
- **I bordi:** un feltro sfilacciato o sporgente può impigliarsi nel giunto tra i due tratti
  della rampa (necessario con il piatto da 200×200 mm), sul raccordo o in una fessura. La colla
  rimasta appiccicosa ha lo stesso effetto.
- **La zavorra:** un pezzo ripiombato con peso o baricentro diversi dagli integri è una terza
  classe di pezzi. In simulazione gli spiombati non arrivano quasi mai in piedi (0–5% dei lanci)
  e sono quelli che bloccano la guida.
- **L'usura:** un PLA ruvido consuma il feltro. È un'altra ragione per avere superfici di
  scorrimento lisce (da provare).

### 5.2 Misurare l'attrito con un provino in PLA

Provino: piastra 160 × 60 × 3 mm, stampata come sarà stampata la rampa (stessa faccia di
scorrimento, stesso verso delle linee).

1. Appoggia il provino su un piano, con un lato contro un libro che fa da cerniera.
2. Metti il pezzo **in piedi** sul provino e solleva lentamente l'altra estremità finché il pezzo
   comincia a scivolare.
3. Leggi l'angolo θ con l'app livella del telefono appoggiato sul provino, oppure misura l'altezza
   h e la distanza orizzontale L: tan θ = h/L. L'attrito è μ ≈ tan θ.
4. Ripeti cinque volte per ogni pezzo e stato della base, e tieni la mediana.
5. Se il pezzo **si ribalta** prima di scivolare (può succedere ai pezzi alti spiombati), la
   misura non vale: usa un pezzo piombato.

Misura in tre momenti:

- **con i pezzi ancora senza feltro**: è l'attrito plastica–PLA, e quello è l'unico momento in cui
  ci sono basi nude;
- con un **feltro originale** integro;
- dopo il **feltro nuovo**.

Registra i risultati in `dati/prove_guida.csv` come prova su campione
([protocollo_prova.md](protocollo_prova.md)), con stato della base e angolo in `note`. La stessa
misura serve a controllare la riparazione: un pezzo che scivola a un angolo molto diverso dagli
altri dello stesso tipo (indicativamente più di 2–3°) ha qualcosa che non va, per esempio colla sul
bordo o feltro storto.

### 5.3 Che cosa scegliere perché la guida sia prevedibile

1. **Un solo stato della base**: tutti i pezzi che entrano nella guida hanno un feltro integro
   dello stesso tipo, montato nello stesso modo. Per le prove basta un **set di prova**: un pezzo
   piombato per tipo, più gli spiombati che vuoi provare, con feltro nuovo, pesati e con il
   baricentro misurato.
2. **Feltro rientrato** di 0,5 mm, senza fibre fuori dal bordo e senza colla appiccicosa.
3. **Zavorre ripristinate** allo stesso peso e allo stesso baricentro degli integri.
4. **Attriti misurati** (§5.2) e messi nella simulazione al posto delle ipotesi.
5. **Lato guida** (da provare): giunti senza gradini in salita nel verso del moto (al più un
   gradino in discesa di 0,1–0,2 mm), spigoli smussati, nessuna fessura trasversale aperta sulla
   superficie di scorrimento, superficie liscia (la faccia stampata sul vetro, oppure la faccia
   superiore lisciata con l'«ironing»).
6. Se resteranno pezzi con la base nuda o spiombati, la guida va provata anche con loro: come
   minimo non devono bloccarla.

## 6. Domande per l'utente

1. Quanti pezzi sono da riparare, e quali (tipo e colore)? *Risposta indicativa (2026-11-23):
   a ogni corso circa un pezzo spiombato su 64, una quota maggiore con il solo feltro perso;
   nessun conteggio preciso.*
2. Gli spiombati sono proprio quelli che hanno perso il feltro? *Sì (2026-11-23).* Hai
   conservato le zavorre cadute?
3. Puoi mandare foto della base con un righello accanto? Servono un pezzo con il feltro integro,
   uno con il feltro rotto e, se possibile, la cavità aperta di uno spiombato (e di un piombato,
   se il feltro è già staccato).
4. Sotto il feltro c'è un tappo o un disco di plastica? La base è piana o ha un incavo con un
   bordino?
5. Che set è (marca, modello o negozio)? La confezione indica la plastica (ABS, polistirene)?
   Di che colore è il feltro originale, e vuoi rifarlo uguale?
6. Hai una bilancia, da cucina o di precisione da 0,1 g, e un calibro?
7. I pezzi passano anche per le mani di bambini (scuola, corsi)? *Sì, corsi nelle scuole: si usa
   l'acciaio.*
8. Vuoi ripiombare tutti gli spiombati, o tenerne alcuni per provare la guida?
9. Vuoi il feltro nuovo solo sui pezzi rotti o su tutto il set di prova della guida?

## Fonti (consultate il 2026-11-22)

Costruzione dei pezzi e zavorre:
- Chess House, guida ai pezzi: <https://www.chesshouse.com/pages/chess-pieces-guide>
- Chess House, Bobby Fischer Ultimate (zavorre stampate nella plastica): <https://www.chesshouse.com/collections/all/products/the-bobby-fischer-ultimate-chess-pieces>
- chess.com, *Fixing chess pieces that rattle*: <https://www.chess.com/article/view/fixing-chess-pieces-that-rattle>
- Forum chess.com: [zavorre libere](https://www.chess.com/forum/view/chess-equipment/fixing-weighted-chess-sets-with-loose-weights), [zavorre che cadono](https://www.chess.com/forum/view/chess-equipment/my-weights-are-falling-out), [frequenza](https://www.chess.com/forum/view/chess-equipment/how-common-are-loose-weights), [pallini di piombo](https://www.chess.com/forum/view/chess-equipment/weighting-plastic-chess-pieces-with-lead-shot-done)
- Le Due Torri (scacco.it), set in plastica: [980 g](https://scacco.it/en/prod/scacchi-da-torneo-in-plastica-staunton-773-16368), [950 g](https://www.scacco.it/en/prod/completo-da-torneo-scacchi-doppio-piombo-scacchiera-bianco-verde-13845), [740–780 g](https://www.scacco.it/en/prod/scacchi-da-torneo-in-plastica-staunton-777-43802), [460 g](https://www.scacco.it/en/prod/scacchi-da-torneo-in-plastica-staunton-772-12343)

Feltro, colle e solventi:
- Forum chess.com: [rifare il feltro](https://www.chess.com/forum/view/chess-equipment/re-felting-a-chess-set), [materiali](https://www.chess.com/forum/view/chess-equipment/trying-to-select-good-felt-material-for-re-felting), [panno e colle su plastica](https://www.chess.com/forum/view/chess-equipment/billiard-felts-for-chess-pieces)
- Vaessen Creative, feltro di poliestere da 1 mm: <https://www.vaessen-creative.com/it/p/vaessen-creative-feltro-multipack-1mm-a4-assortito-60x-10429-009>
- Simonis 760: <https://www.simoniscloth.com/product/simonis-760/>
- Chess House, spessore dei dischi: <https://www.chesshouse.com/a/answers/6411898/How-thick-are-the-pads>
- Feltrini per mobili, spessori: <https://www.ilprodottomigliore.it/feltrini-per-mobili>
- Henkel, schede tecniche: [Pattex Contact Adesivo Trasparente](https://datasheets.tdx.henkel.com/PATTEX-Contact-Transparent-it_IT.pdf), [Pattex Contact Mastice Universale](https://datasheets.tdx.henkel.com/PATTEX-Contact-it_IT.pdf)
- Wacker, silicone acetossilico e metalli: <https://www.wacker.com/h/en-us/silicone-sealants/wacker-brand/wacker-as---acetoxy-sealant/p/000034015>
- Permabond, aloni del cianoacrilato: <https://permabond.com/how-do-i-prevent-white-powdery-residue-when-using-instant-adhesives/>
- Wikipedia, colla a caldo: <https://en.wikipedia.org/wiki/Hot-melt_adhesive>; limonene: <https://en.wikipedia.org/wiki/Limonene>
- Health Canada, compatibilità dei solventi (tabella 3): <https://www.canada.ca/en/environment-climate-change/services/canadian-environmental-protection-act-registry/publications/microbeads-toiletries-method-445-0/chapter-2.html>

Attrezzi e zavorre alternative:
- Olfa CMP-1: <https://www.schleiper.com/onlinecatalogue/articles/OLFCMP1--olfa-cmp-1-circle-cutter-diameter-1-to-15cm?lang=en>
- Fustelle: [Hoffmann 34 mm](https://www.hoffmann-group.com/IT/it/hoi/p/832001-34), [Kukko 2–30 mm](https://www.misterworker.com/it/kukko/set-fustelle-con-manico-2-30mm-15-pz/58964.html)
- Würth, contrappesi adesivi in acciaio: <https://eshop.wuerth.de/Steel-adhesive-weight-For-passenger-cars-BAW-FE-ADH-W19X38MM-1000X5G-ROLL-5KG-/083014%20415.sku/en/US/EUR>
- Pasta di tungsteno: [Pinewood Pro](https://pinewoodpro.com/pinewood-derby-tungsten-weights.htm), [Derby Dust](https://www.derbydust.com/shop/tungsten-putty/)

Piombo:
- HealthyWA: <https://www.healthywa.wa.gov.au/Articles/J_M/Lead-exposure-and-fishing-gear>
- Illinois Department of Public Health: <https://dph.illinois.gov/content/dam/soi/en/web/idph/files/publications/lead-safety-fishermen-041516.pdf>
- UFSP (Svizzera): <https://www.bag.admin.ch/it/piombo-tossico-ma-inevitabile>
- Regolamento (UE) 2026/2501: [sintesi ChemRadar](https://chemradar.com/en/news/detail/g4mm6valtiio), [testo GUUE (es)](https://www.boe.es/doue/2026/2501/L00001-00007.pdf)

Stampante:
- UltiMaker, print core: <https://support.ultimaker.com/articles/Knowledge/000002903>
