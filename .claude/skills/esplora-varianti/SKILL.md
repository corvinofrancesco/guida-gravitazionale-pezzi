---
name: esplora-varianti
description: Prova in simulazione varianti della guida gravitazionale su tutti e sei i pezzi degli scacchi, delegando all'agente esploratore-varianti. Uso - /esplora-varianti <obiettivo>, es. /esplora-varianti più re in piedi senza bloccare gli spiombati
---

L'utente vuole esplorare varianti della guida in simulazione. Obiettivo indicato: **$ARGUMENTS**

1. Se l'obiettivo è vuoto o troppo vago, chiedi all'utente cosa vuole migliorare
   (es. quale pezzo, quale orientamento, quale vincolo), con una sola domanda.
2. Controlla che esista `simulazione/.venv/bin/python`; se manca, indica all'utente i comandi
   di installazione in `simulazione/README.md` e fermati.
3. Avvia l'agente `esploratore-varianti` passandogli l'obiettivo e, se rilevanti, le
   informazioni utili emerse nella conversazione (es. nuove misure o prove fisiche).
4. Riporta all'utente il risultato dell'agente in modo sintetico e comprensibile:
   raccomandazione, tabella per pezzo, limiti, prossima prova fisica, percorso del registro.
   Ricorda che si tratta di **ipotesi da simulazione**, non di un risultato validato.
5. Non fare commit: chiedi all'utente se vuole salvare il registro della campagna nel repo.
