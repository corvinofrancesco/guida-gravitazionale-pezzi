# AGENTS.md — istruzioni per gli agenti AI

Questo file vale per **qualsiasi agente** (Claude Code, GitHub Copilot, Codex, Cursor…).
Leggilo prima di qualsiasi modifica. Le istruzioni qui **prevalgono** sui comportamenti
di default.

## Cos'è questo progetto

Prototipo **sperimentale** di una *guida gravitazionale per pezzi degli scacchi*
realizzabile in **cartone**: riceve pezzi disordinati e prova a portarli in verticale
sfruttando la gravità (tre moduli — imbuto, rampa con raddrizzatore, uscita).
Il deliverable sono **sagome di taglio in SVG, scala 1:1, su fogli A4**, prodotte da un
**unico generatore Python**. Dettagli completi nel [README.md](README.md).

## Regola numero uno (non negoziabile)

> **Il meccanismo NON è validato.** La gravità non raddrizza un pezzo da qualunque
> orientamento. Nessun agente può dichiarare "funzionante/validato" una geometria:
> solo una **prova fisica fatta da un umano** può farlo. Proponi modifiche come
> *ipotesi sperimentali* e lascia regolabili/ri-tagliabili le parti critiche.

## Architettura: il generatore è l'unica fonte di verità

- **Per le sagome si modifica solo [`genera_svg.py`](genera_svg.py)**. Le **misure si cambiano nel
  blocco `CONFIG`** in cima al file (mm, con commenti): i *builder* di parte
  (`ramp_floor`, `comb_part`, `prop_part`, `trapezoid_wall`, …) leggono da lì. Le
  pagine `assembly_page` / `montaggio_*` / `quote_page` contengono disegni
  schematici con coordinate proprie.
- **Gli SVG in `svg/` sono OUTPUT generati** e **non sono versionati** (`.gitignore`).
  **Non editarli mai a mano.** Si rigenerano con un comando.
- Nessuna dipendenza esterna: **solo libreria standard Python** (3.9+). Non aggiungere
  dipendenze senza motivo forte e senza dichiararlo nella PR.
- **Eccezione: la cartella [`dati/`](dati/README.md)** contiene misure reali dei pezzi (CSV) e uno script di controllo. Non influisce sulle sagome e si modifica a parte. Ogni valore ha `stato` (`norma`/`dichiarato`/`stimato_foto`/`misurato`), `fonte` e `data`: non presentare come `misurato` ciò che è stimato. Dopo ogni modifica: `python3 dati/verifica_dati.py`.
- **Eccezione: la cartella [`simulazione/`](simulazione/README.md)** contiene la simulazione fisica 3D (MuJoCo) che legge `CONFIG` da `genera_svg.py` senza modificarlo. Ha **dipendenze esterne** proprie (`simulazione/requirements.txt`, in un ambiente virtuale `simulazione/.venv`, non versionato); il generatore resta solo libreria standard. I risultati sono **ipotesi** (attrito, masse e baricentro non misurati): servono a scartare o scegliere varianti prima di costruirle, **mai a dichiarare validato** il meccanismo.
- **Eccezione: la cartella [`costruzione/`](costruzione/README.md)** contiene materiali, utensili, procedure e protocollo di prova per costruire il prototipo. È documentazione e non cambia le sagome. Le indicazioni sul materiale sono ipotesi da provare, mai «validate»: i risultati delle prove vanno in `dati/prove_guida.csv`.

## Come lavorare (ciclo minimo)

```bash
python3 genera_svg.py        # rigenera svg/ e stampa un report di auto-verifica
```

Il generatore **si auto-verifica** e fallisce (exit ≠ 0) se qualcosa non va:
- tutti i tracciati chiusi per costruzione;
- ogni file SVG è XML ben formato;
- ogni parte rientra nell'area utile A4;
- nessuna sovrapposizione tra parti sullo stesso foglio.
Se tocchi una misura, **rilancia il generatore** e controlla che il report sia pulito.

## Regole d'oro

1. **Lingua italiana** in codice, commenti, testi delle sagome e messaggi.
2. Rispetta la **legenda delle linee**: continuo = taglio · tratteggiato = piega ·
   tratto-punto = allineamento/registro · retino = incollaggio.
3. **Un disegno per parte**: la quantità si indica sull'etichetta ("RITAGLIARNE N"),
   non duplicando la sagoma.
4. Ogni componente citato nei **disegni d'assieme** deve avere il suo **codice
   richiamato** (A1, B3, …). La nomenclatura è inutile se non compare nei disegni.
5. **Obiettivo: una soluzione utilizzabile il prima possibile.** Decisione dell'utente
   (2026-11-16): sono ammessi cartone e **stampa 3D** (stampante presente, da mettere in
   funzione); gli unici vincoli sono tempo, utensili e materiali disponibili
   ([`costruzione/inventario.md`](costruzione/inventario.md)). Motori ed elettronica
   restano esclusi finché l'utente non decide diversamente.
6. Evita parti troppo sottili/fragili per il cartone.
7. Non introdurre una **vista prospettica come sostituto** delle sagome di taglio.

## Flusso di lavoro con verifica umana

- **Mai push diretto su `main`.** Lavora su un **branch** e apri una **Pull Request**.
- La CI (`.github/workflows/verify.yml`) a ogni PR: esegue il generatore, **rasterizza
  gli SVG in PNG** e li pubblica come *artifact* (`anteprime-png`, `sagome-svg`).
- Il **revisore umano** (CODEOWNERS) scarica le anteprime, le guarda, eventualmente
  stampa e prova fisicamente, poi **approva e mergia**. L'agente non mergia da solo.
- Compila la **checklist** del template di PR.

## Convenzioni PR/commit

- Messaggi in italiano, imperativi e sintetici (es. "rampa: riduci il canale a 32 mm").
- Una PR = una modifica coerente. Spiega **cosa** cambia e **cosa deve osservare/provare
  l'umano** (le modifiche al raddrizzatore vanno sempre provate fisicamente).
- Non committare file in `svg/` o `anteprime/` (sono ignorati apposta).
