# Stazione di riconoscimento (modulo D, architettura B)

Software della stazione che riconosce tipo e colore dei pezzi (vedi la sezione «Architettura» del
[README principale](../README.md)). Si esegue sul **Raspberry Pi** con una **webcam USB**.

Per ora c'è solo la **prova di riconoscimento** (`prova_riconoscimento.py`): prima di stampare
qualsiasi parte, verifica se sagoma e luminosità viste dalla webcam bastano a distinguere i 6 tipi
e i 2 colori. È una prova di fattibilità, non una validazione.

## Preparazione (una volta)

La lista completa dei preparativi, compresa la configurazione da zero dei due Raspberry e il
collegamento SSH dal Mac, è nella [scheda dei preparativi](preparativi.md).

Sul Raspberry Pi 4 (Raspberry Pi OS a 64 bit; va bene anche il Pi 3):

```bash
sudo apt update && sudo apt install -y python3-opencv v4l-utils
v4l2-ctl --list-devices        # la webcam deve comparire, di solito come /dev/video0
```

Copia sul Raspberry la cartella `stazione/` (chiavetta USB, oppure `scp`) ed entra nella cartella.

## Allestimento

Servono: un **fondo colorato** opaco, **blu o verde** (non bianco né nero: deve staccare sia dai
pezzi bianchi sia dai neri), il più grande possibile: un A3, due fogli A4 affiancati o un panno.
Poi una **moneta da 2 euro** per la scala, una **lampada** e del nastro.

La webcam in uso (1080p, fuoco fisso, grandangolo 110°, correzione automatica della luce) a 30 cm
inquadra circa 75×42 cm: il fondo non riempirà l'inquadratura, e non serve. Basta che intorno non
si muova niente durante la prova.

**Vista dall'alto** (pezzi coricati, come sulla piattaforma della stazione):

1. Fondo colorato sul tavolo, fissato con il nastro.
2. Webcam **ferma** a 25–40 cm sopra il fondo, puntata dritta in basso: con la sua clip sul bordo
   di una mensola, oppure sul treppiede in dotazione appoggiato su qualcosa di stabile e inclinato
   verso il basso.
3. Lampada vicino alla webcam, puntata in basso: così le ombre restano sotto i pezzi. Niente sole
   diretto; la luce non deve cambiare durante la sessione.
4. `python3 prova_riconoscimento.py anteprima`: con lo schermo collegato si apre una finestra dal
   vivo, altrimenti salva `anteprima.jpg`. Mostra anche la **nitidezza al centro**: con la moneta
   al centro prova 2–3 distanze (per esempio 25, 30 e 40 cm) e tieni quella con il valore più
   alto, perché il fuoco è fisso.
5. Segna con il nastro un riquadro di circa 15×10 cm al centro dell'inquadratura: i pezzi vanno
   lì, perché ai bordi il grandangolo deforma l'immagine.

Lo script lavora a 1920×1080 e **blocca esposizione e bilanciamento automatici** della webcam dopo
averli lasciati assestare (serve `v4l-utils`). Se le foto vengono troppo scure o troppo chiare,
rilancia con `--non-bloccare`: l'analisi compensa comunque i cambi di luce generali.

**Vista di lato** (pezzi in piedi; facoltativa, per capire se serve una seconda telecamera): webcam
sul tavolo, orizzontale, a circa 30 cm dal pezzo; lo stesso foglio colorato dietro, appoggiato in
verticale a un libro o al muro, e un altro sotto.

## Prova

```bash
python3 prova_riconoscimento.py acquisisci --vista alto
```

Lo script chiede, nell'ordine:

1. una foto del **solo sfondo**;
2. una foto della **moneta** al centro (serve per convertire i pixel in millimetri);
3. **36 foto**, un pezzo alla volta: 6 tipi × 2 colori × 3 posizioni. Ogni volta dice quale pezzo
   mettere e dove (al centro, ruotato di 45°, verso un angolo); si preme Invio per scattare
   (`r` rifà la foto precedente, `s` salta, `q` esce).

Ci vogliono circa 10 minuti. Poi:

```bash
python3 prova_riconoscimento.py analizza prove/<data>_alto
```

L'analisi scrive `risultati.csv`, `riepilogo.md` (misure per pezzo, percentuale di tipi e colori
riconosciuti, tempo di analisi per foto) e le immagini `controllo/`, dove il contorno rosso deve
seguire il pezzo. Se prende anche le ombre, rilancia con `--soglia 40`; se taglia i pezzi bianchi,
con `--soglia 20`.

Da riportare nel progetto: `riepilogo.md`, `risultati.csv` e qualche immagine di `controllo/`.
Le foto restano fuori dal repo (`prove/` non è versionata).
