# Inventario di materiali e utensili

Compilato con le informazioni date dall'utente il 2026-11-16. Aggiornalo quando cambia.

## Disponibile

| Voce | Dettaglio | Note |
|---|---|---|
| Cartone | **ondulato a onda singola**, spessore **3 mm**, solo **ritagli** (circa A4) | quantità: il meno possibile, vedi «Stima del cartone»; eventuale acquisto da valutare |
| Taglierino | sì | lama nuova per ogni sessione di taglio; segmenti da spezzare quando non tagliano |
| Graffettatrice manuale leggera (sparapunti da legno/tappezzeria) | sì, punte **~5 mm** (stima a occhio, da misurare) | già usata con pannelli di plastica dietro o fissando su compensato da 5 mm; le punte non si ripiegano: serve un supporto dietro |
| Pinzatrici (graffette ripiegate) | sì | forano **3 mm**: adatte a unire un singolo strato di cartone a nastro/cartoncino o a sovrapposizioni sottili; su due strati (6 mm) da provare |
| Stampante | HP DeskJet 2721e, A4 | non stampa i primi ~13 mm dall'alto: usare i file già tarati (`dati/strumenti/`) |
| Piani rigidi | pannello di compensato da 5 mm; **tavole 2×60×80 cm** | una tavola fa da base di lavoro e di prova (vedi «Fissaggi») |
| Stampante 3D | **Ultimaker 3**, doppio estrusore, piatto **215×215×200 mm** con un solo estrusore attivo (197×215 con due), **due print core AA 0.4** (confermati dall'utente il 2026-11-22) | materiale principale: **PLA**; vedi sotto |
| Stampante 3D di riserva | Prusa i3 | ferma da tempo, **funzionamento incerto**: non contarci |
| Raspberry Pi | **due**, con caratteristiche diverse (modelli da indicare) | controllore `G` della stazione (architettura B, vedi README) |
| Webcam USB | sì, già configurata una volta sul Raspberry Pi: 1080p a 30 fps, **fuoco fisso**, grandangolo 110°, correzione automatica della luce (HDR), microfono, clip e treppiede, cavo 1,8 m | telecamera `D1` della stazione; il fuoco fisso e la luce automatica condizionano la prova (vedi `stazione/README.md`) |
| ESP32-CAM | forse (l'utente non ricorda) | alternativa più economica alla webcam, per ora non usata |
| Bilancia | da 0,1 g, **stato da verificare** (prova con monete, vedi `riparazione_pezzi.md` §3.5) | pesate dei pezzi e soglie degli spiombati |

## Da procurarsi (proposta, in ordine di utilità)

| Voce | Perché | Alternativa |
|---|---|---|
| Righello in metallo (almeno 40 cm) | guida per il taglierino | squadra in alluminio |
| Tappetino da taglio (A3) o cartone di scarto | protegge il tavolo e la lama | tavola di legno sacrificale |
| Cartoncino sottile 0,3–0,5 mm | la striscia `B5` non può essere in cartone da 3 mm | cartelletta, copertina di quaderno |
| Colla vinilica o colla stick forte | incollare la sagoma stampata sul cartone e le unioni | colla spray removibile |
| Nastro di carta | unioni regolabili e provvisorie | nastro biadesivo per fissaggi |
| Calibro (anche economico, plastica) | misurare lo spessore reale del cartone e le quote dopo il taglio | strisce di carta calibrate |
| Bilancia da cucina | peso dei pezzi (dati/) | — |

## Stampante 3D

Ammessa dalla decisione dell'utente del 2026-11-16 (regola 5 di `AGENTS.md`). Materiale
principale: PLA. Vincoli che contano per il progetto:

- **Piatto 215×215 mm** con un solo estrusore attivo (in Cura va disattivato quello non
  usato, altrimenti l'area scende a 197×215), altezza utile 200 mm. Fermagli del vetro e brim
  tolgono spazio: il progetto in `stampa3d.md` tiene ogni parte entro 180×180×180 mm. Una
  rampa più lunga va **divisa in tratti** con un giunto.
- **Print core: due AA 0.4**, adatti al PLA con i profili standard di Cura. Senza un core BB
  non si stampano supporti solubili in PVA: tutte le parti vanno progettate **senza
  supporti**.
- **Tempo di stampa**: una guida intera richiede molte ore. Conviene stampare prima solo le
  parti critiche (raccordo rampa → uscita, guide `C2`) e verificarle.
- L'**attrito PLA–base del pezzo** non è misurato: va misurato su un provino stampato
  (piano inclinato fino allo slittamento) prima di fidarsi della simulazione.

## Stima del cartone

Calcolata sugli ingombri delle sagome (report di `genera_svg.py`), quindi per eccesso sulla
superficie e senza contare la disposizione reale sui ritagli.

| Gruppo | Parti | Superficie (mm²) |
|---|---|---:|
| Imbuto | A1 ×2, A3 ×2, A5, A6 ×2 | 65 788 |
| Rampa | B1, B2 ×2, B3 ×2, B4 ×2 | 83 960 |
| Gambe | B6 ×2, a 2 strati | 30 816 |
| Base | BP1, a 2 strati | 56 280 |
| Uscita | C1, C2 ×2 | 16 720 |
| **Totale** | 20 pezzi in cartone 3 mm (B5 è cartoncino) | **253 564 ≈ 4,1 A4** |

- La parte più grande (BP1, 140×201 mm) entra in un A4: i **ritagli formato A4 bastano**.
- Con gli sprechi di disposizione e un terzo di scarto per prove e rifacimenti: **circa 8 A4**.
  Il valore va corretto dopo il campione di piegatura (`procedure.md`, passo 0).
- **Base BP1 a un solo strato** (ipotesi, da provare): con la tavola 2×60×80 cm sotto, la
  rigidità la dà la tavola; BP1 serve solo per le linee di registro (cerniera della rampa,
  impronta del modulo C). Risparmio ~0,45 A4: superficie **≈ 3,6 A4**, con disposizione e
  scarto **circa 7 A4**. Non eliminarla: senza le linee di registro si perdono i riferimenti
  di montaggio.
- **Ondulato e direzione delle onde**: tagliare le parti lunghe (B2, B3, C2, B1) con le onde
  **parallele al lato lungo**, dove il cartone è più rigido; le pieghe vengono meglio
  **parallele alle onde**. Annotare sulla sagoma la direzione scelta prima di tagliare.

## Fissaggi con quello che hai (da provare sul campione)

- **Pinzatrice che fora 3 mm**: unioni sovrapposte di un solo strato, linguette, cartoncino B5
  sulle B4. Su due strati (B6, BP1) provarla prima su un ritaglio.
- **Sparapunti (punte ~5 mm)**: le punte non si ripiegano, quindi non unisce cartone a
  cartone. Su legno attraversano 3 mm di cartone e entrano solo **~2 mm** nella tavola: presa
  debole, da provare su un ritaglio. Due strati (6 mm) non arrivano al legno.
  Uso proposto: **fissare BP1 (1 strato) alla tavola** in 4–6 punti, lontano dalle linee di
  registro; se non tiene, nastro di carta o biadesivo sul perimetro.
- Le parti **regolabili** (canali B3/C2, paratia A5, soglia) restano a **nastro di carta**:
  le graffette non si spostano senza rovinare il cartone.

## Domande risolte (2026-11-16)

1. Cartone **ondulato a onda singola**, 3 mm, disponibile **solo in ritagli**.
2. Quantità: **minimizzare** il numero di fogli; l'acquisto è da valutare (stima sopra: ~8 A4).
3. La «ciappatrice» è una **graffettatrice manuale leggera** da legno/tappezzeria; sono
   disponibili anche **pinzatrici che forano 3 mm**.

4. Piano rigido: compensato da 5 mm e **tavole 2×60×80 cm** → BP1 a 1 strato sulla tavola.
5. Punte dello sparapunti: **~5 mm**, stima a occhio.

## Domande aperte

1. Misurare la lunghezza reale delle punte dello sparapunti quando possibile.
