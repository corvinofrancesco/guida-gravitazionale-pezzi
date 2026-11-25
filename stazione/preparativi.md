# Scheda dei preparativi: prova di riconoscimento

Serve a organizzare la prova descritta in [README.md](README.md): verificare se la webcam
distingue i 6 tipi di pezzo e i 2 colori, prima di stampare qualsiasi parte.

**Tempo stimato:** configurazione dei due Raspberry circa 1 ora (anche giorni prima), allestimento 20
minuti, foto 10 minuti per vista, analisi pochi minuti.

## 1. Materiale da avere sul tavolo

- [ ] Raspberry Pi 4 con alimentatore e scheda SD (Raspberry Pi OS a 64 bit), collegato alla rete
- [ ] Webcam USB 1080p con clip o treppiede
- [ ] Fondo colorato **opaco**, **blu o verde**, almeno A3: cartoncino, due fogli A4 affiancati o
      un panno liscio. Niente fondi lucidi, bianchi o neri
- [ ] Una **moneta da 2 euro** (serve per la scala)
- [ ] Una **lampada** da tavolo, meglio a LED, ed eventualmente una prolunga
- [ ] Nastro di carta (per fissare il fondo e segnare il riquadro)
- [ ] Un appoggio per tenere la webcam ferma a **25–40 cm** sopra il tavolo, puntata in basso: il
      bordo di una mensola, il braccio della lampada o il treppiede in dotazione
- [ ] Un metro o un righello, per misurare la distanza della webcam
- [ ] **12 pezzi**: un re, una regina, un alfiere, un cavallo, una torre e un pedone per ciascun
      colore, possibilmente integri (con feltro e zavorra)
- [ ] Facoltativo, per una seconda prova: qualche spiombato e qualche pezzo senza feltro

## 2. Configurare i due Raspberry da zero (una volta sola, anche giorni prima)

Il Mac non è mai stato collegato ai Raspberry e i due Raspberry vanno configurati da capo. Si
preparano le schede SD dal Mac con **Raspberry Pi Imager**, che imposta già rete, utente e SSH:
non servono monitor e tastiera sui Raspberry.

**Cosa serve:**

- [ ] Due schede **microSD** da almeno 16 GB (classe A1), una per Raspberry. **La scrittura
      cancella tutto**: se le schede attuali contengono qualcosa da tenere, copiarlo prima
- [ ] Un lettore di schede per il Mac (di solito basta l'adattatore da microSD a SD)
- [ ] Gli alimentatori: Pi 4 USB-C 5 V 3 A; Pi 3 micro-USB 5 V 2,5 A
- [ ] Nome e password della rete Wi-Fi (oppure un cavo di rete verso il router)

**Sul Mac, una volta:**

- [ ] Creare la chiave SSH (sul Mac non c'è ancora): `ssh-keygen -t ed25519`, Invio a tutte le
      domande (oppure una passphrase). Crea `~/.ssh/id_ed25519.pub`
- [ ] Installare **Raspberry Pi Imager** da <https://www.raspberrypi.com/software/>

**Per ciascun Raspberry** (prima il Pi 4, poi il Pi 3), in Imager:

- [ ] *Dispositivo*: Raspberry Pi 4 (oppure Raspberry Pi 3)
- [ ] *Sistema operativo*: **Raspberry Pi OS Lite (64-bit)** (in «Raspberry Pi OS (other)»): senza
      desktop, si usa da SSH. Lo stesso sistema su entrambi semplifica tutto; il Pi 3 lo regge
- [ ] *Scheda*: la microSD
- [ ] *Modifica impostazioni* (personalizzazione del sistema):
  - nome host: `stazione-pi4` (oppure `stazione-pi3`);
  - nome utente e password: a scelta, uguali sui due Pi. **Non scriverli mai in chat**;
  - Wi-Fi: nome, password, paese `IT` (non serve se si usa il cavo);
  - fuso orario `Europe/Rome`, tastiera `it`;
  - scheda *Servizi*: **abilita SSH** → *consenti solo l'autenticazione con chiave pubblica*,
    con la chiave del Mac (`~/.ssh/id_ed25519.pub`; Imager di solito la propone da sola)
- [ ] Scrivere la scheda, inserirla nel Raspberry, accendere e **aspettare 2–3 minuti** (il primo
      avvio è lento)
- [ ] Dal Mac: `ssh utente@stazione-pi4.local` (oppure `stazione-pi3.local`), rispondere `yes`
      alla domanda sull'impronta (*fingerprint*). Se il nome `.local` non risponde, cercare
      l'indirizzo del Raspberry nella pagina del router e usare quello
- [ ] Sul Raspberry aggiornare e installare (sul Pi 3 ci vuole di più):
      `sudo apt update && sudo apt full-upgrade -y && sudo apt install -y python3-opencv v4l-utils`
- [ ] Collegare la webcam al Pi 4 e controllare che compaia: `v4l2-ctl --list-devices` (di solito
      `/dev/video0`)

**Per far lavorare Claude Code sui Raspberry** (consigliato: copia i file, installa, lancia
l'analisi; tu ti occupi solo dei pezzi):

- [ ] Comunicare a Claude il **nome utente** e i **nomi host** (`stazione-pi4.local`,
      `stazione-pi3.local`). La chiave SSH è già sul Mac: niente password in chat

Se invece fai da solo: dal repo sul Mac `scp -r stazione utente@stazione-pi4.local:~/`, poi sul
Raspberry `cd ~/stazione`.

## 3. Allestimento (il giorno della prova)

- [ ] Fondo colorato sul tavolo, ben teso e fissato con il nastro
- [ ] Webcam ferma sopra il fondo, puntata dritta in basso
- [ ] Lampada accanto alla webcam, puntata in basso; tende chiuse o niente sole diretto. La luce
      non deve cambiare durante la prova
- [ ] `python3 prova_riconoscimento.py anteprima` con la moneta al centro: prova 25, 30 e 40 cm e
      tieni la distanza con la **nitidezza** più alta
- [ ] Segnare con il nastro un riquadro di circa 15×10 cm al centro dell'inquadratura
- [ ] Togliere la moneta; nell'inquadratura non deve muoversi niente (cavi, fogli, oggetti)

## 4. Prova vista dall'alto (pezzi coricati), circa 10 minuti

`python3 prova_riconoscimento.py acquisisci --vista alto`

- [ ] Foto dello **sfondo vuoto**
- [ ] Foto della **moneta** al centro del riquadro, poi toglierla
- [ ] **36 foto**: lo script chiede ogni volta quale pezzo mettere e dove (al centro, ruotato di
      45°, verso un angolo)

Regole durante le foto:
- premere Invio **con le mani fuori dall'inquadratura** e senza fare ombra sul fondo;
- non toccare webcam, lampada e fondo;
- se una foto viene male, scrivere `r` per rifarla.

## 5. Prova vista di lato (facoltativa), circa 10 minuti

Serve a capire se conviene una seconda telecamera per i pezzi in piedi.

- [ ] Webcam sul tavolo, orizzontale, a circa 30 cm dal pezzo
- [ ] Fondo colorato dietro (in verticale, appoggiato a un libro o al muro) e sotto
- [ ] `python3 prova_riconoscimento.py acquisisci --vista lato` e le stesse foto, pezzi in piedi

## 6. Analisi e risultati

- [ ] `python3 prova_riconoscimento.py analizza prove/<data>_alto` (e `_lato`, se fatta)
- [ ] Guardare qualche immagine in `prove/<data>_alto/controllo/`: il contorno rosso deve seguire
      il pezzo
- [ ] Portare nel progetto `riepilogo.md`, `risultati.csv` e qualche immagine di controllo (se
      Claude ha l'accesso SSH, li recupera lui)
- [ ] Facoltativo: copiare la cartella sul **Pi 3** e lanciare lì `analizza`, per sapere se basta
      per la stazione (lo script riporta il tempo per foto)

## 7. Annotazioni

| Voce | Valore |
|---|---|
| Data | |
| Raspberry usato | |
| Distanza webcam–tavolo (cm) | |
| Nitidezza a 25 / 30 / 40 cm | |
| Fondo usato (materiale, colore) | |
| Luce (lampada, finestra, ora) | |
| Automatismi bloccati (messaggio dello script) | |
| Problemi osservati | |

## 8. Se qualcosa non va

| Problema | Cosa fare |
|---|---|
| «Webcam non trovata» | `ls /dev/video*`; se è un altro numero, aggiungere `--camera 1` |
| Foto troppo scure o chiare | rilanciare con `--non-bloccare` |
| Il contorno prende anche le ombre | `analizza` con `--soglia 40` e lampada più vicina alla webcam |
| I pezzi bianchi vengono tagliati | `analizza` con `--soglia 20` |
| Immagine sfocata | cambiare distanza e ricontrollare la nitidezza |
| «Non trovo la moneta» | rifare la sessione con la moneta ben al centro e il fondo libero |
