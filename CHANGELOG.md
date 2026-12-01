# Changelog

All notable changes to Franchetti Raw Converter Pro are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [2.59.0] - 2026-12-01

### Added
- **Interfaccia inglese completa.** Tutta l'interfaccia — finestra principale,
  regolazioni avanzate, anteprima, Wi-Fi FTP, tethering, prestazioni, analisi
  batch, preset e messaggi d'errore — è disponibile in inglese.
- **Lingua scelta dalla preferenza, non dal caso.** Al primo avvio il programma
  segue la lingua di Windows (italiano o inglese); la scelta si cambia in
  *Avanzate → Lingua / Language* e si applica al riavvio. La preferenza è
  salvata in `%APPDATA%\FranchettiRawConverterPro\impostazioni.json`.
- **Installer bilingue.** Il setup chiede la propria lingua (italiano o
  inglese) e localizza anche le voci del menu Start e i messaggi di sistema.
- `tools/smoke_test.py`: verifica in un comando che `main.py` compili, che la
  finestra si apra e si chiuda e che due conversioni dello stesso RAW
  producano gli stessi pixel.

### Changed
- Le chiavi di traduzione sono le stringhe italiane: se una traduzione manca,
  il programma mostra l'italiano e scrive un avviso nel log, invece di
  interrompersi o mostrare una chiave tecnica.
- L'installer include anche `README.en.md`.

### Fixed
- Nessuna regressione nel motore di conversione: la verifica automatica
  confronta i **pixel** decodificati (non i byte JPEG, che cambiano per nome
  file in IPTC e timestamp ICC). Hash di riferimento sul RAW di prova:
  `c4d66c39a9a8d588e16e8930f034db95a24d4a1032d407854833512128e64584`.

---

## [2.58.2] - 2026-11-18

### Fixed
- **Anteprima PRIMA/DOPO più robusta.** Se un RAW non accetta la lettura a
  metà risoluzione (sensori X-Trans, file compressi), l'anteprima restava
  vuota: ora si prova la decodifica piena e, in ultima istanza, la miniatura
  incorporata nel file. Gli errori di anteprima non sono più silenziosi:
  finiscono nel log e con una riga nel tab Log.
- **Linux: avvio e batch con l'eseguibile PyInstaller.** Da Python 3.14 il
  metodo predefinito per i processi su Linux è `forkserver`: con un bundle
  `--onefile` ogni worker riapriva il programma intero, si ri-estraeva in
  `/tmp` e ne apriva altri, fino a esaurire RAM e swap (`Ucciso`). Ora, quando
  il programma è impacchettato su Linux/macOS, il batch usa i thread; si può
  forzare con `FRC_THREADS=1`.
- **Log in una cartella valida su ogni sistema.** `franchetti_log.txt` (e
  `sony_diagnosi.txt`) non vengono più scritti in `Desktop`, che su Linux si
  chiama `Scrivania` o non esiste: ora vanno nella cartella dati dell'app
  (`%APPDATA%` su Windows, `~/.local/share` su Linux).
- **Riga di avvio nel log** con versione di Python, PID, PPID, metodo dei
  processi e argomenti: serve a riconoscere subito eventuali copie del
  programma.

### Added
- `tools/diagnosi_linux.sh`: campiona memoria, numero di copie del processo e
  processi più pesanti durante l'avvio, e scrive un report da allegare alle
  segnalazioni.
- `LINUX_MACOS.md`: guida per avviare dalla sorgente su Linux e macOS, con Tk
  per distribuzione, primo avvio su macOS, percorso del log, limiti dichiarati
  e cosa allegare a una segnalazione.

### Changed
- Su Linux la build usa `--onedir` (i file restano accanto all'eseguibile):
  niente più estrazione in `/tmp` a ogni avvio. Con `FRC_ONEFILE=1` si può
  tornare a `--onefile`. La build avvisa se la Python è 3.14 o superiore.

---

## [2.58.1] - 2026-11-12

### Added
- **Preset nativi `.frcpreset`**: JSON validato con `look` e `output`
  facoltativo; esclusi percorsi, cloud, FTP e copyright.
- **Gestione preset in app**: salva, importa, esporta, elimina e applica con
  anteprima; i sei preset storici sono migrati al nuovo formato.
- **Pacchetti preset** con `manifest.json` e checksum SHA-256, import manuale
  da file o ZIP. Pack ufficiale di esempio in `presets_pack/`.
- **Import XMP (beta)** con mappatura parziale e avviso esplicito.
- **LUT 3D `.cube`** con interpolazione trilineare, intensità e calcolo a blocchi.
- **Profilo Veloce**: denoise non-locale a metà risoluzione e stima del rumore
  campionata (-39% sul test da 24 MP a 3000 px).

### Changed
- Luminanza riusata tra le fasi tono/colore/dettaglio: nessun cambiamento di
  output.
- Bilanciato e Massima qualità mantengono la stima del rumore a piena
  risoluzione; sul test l'output di Bilanciato resta identico pixel per pixel.

### Fixed
- Linux: filtro `.RAF` maiuscolo, core fisici da `/proc/cpuinfo`, memoria da
  `/proc/meminfo`, semafori rilasciati con `wait=True`, messaggio di dipendenza
  più chiaro.
- Versione applicazione, installer e metadati aggiornati a **2.58.1**.

---

## [2.58.0] - 2026-11-02

### Added
- **Pannello PRESTAZIONI adattive** nel tab Batch.
  - rilevamento core fisici/logici senza `psutil` (API Windows via ctypes);
  - profili **Veloce**, **Bilanciato**, **Massima qualità** con denoise e nitidezza coerenti;
  - numero processi automatico (RAM libera + core) oppure slider manuale;
  - **BENCHMARK SUI MIEI FILE** su 1-2 file reali in cartella temporanea;
  - stima del batch, **file/min** ed **ETA** durante la conversione.
- **Soglia multicore adattiva**: niente pool per batch piccoli o file leggeri;
  il pool parte solo quando il lavoro stimato lo giustifica, salvo override manuale.
- **Galleria cliente HTML** in `Galleria_Cliente/<sessione>/index.html` con
  miniature, checkbox, **Copia selezione**, **Scarica elenco .txt**, `loading="lazy"`.
- **Cartelle FTP per sessione** per `Originali`, `Anteprime_Cliente` e `Galleria_Cliente`.
- **Copyright nei metadati**: EXIF `Artist`, `Copyright`, `ImageDescription` e
  IPTC `By-line`, `Copyright Notice`, `Caption-Abstract`, `Object Name`.
  Scrittura IPTC diretta in APP13/Photoshop 3.0, senza dipendenze aggiuntive.
- **Invio automatico opzionale** delle anteprime FTP ai cloud attivi
  (Telegram/Dropbox), spento per default.

### Changed
- Anteprima PRIMA/DOPO con `ImageOps.contain` e fondo neutro: nessun taglio
  sui ritratti verticali.
- Overlay FTP sempre con Pillow: Unicode e `©` corretti anche senza OpenCV.
- Troncamento automatico con ellissi per watermark e testi FTP lunghi.
- Log pyftpdlib ridotti a WARNING e rimossi i doppi messaggi nel tab Log.
- Rimossa la variabile inutilizzata `_anteprima_ctk`.
- Versione applicazione e installer aggiornate a **2.58.0**.
- Documentazione completa aggiornata: README, guida Markdown/HTML, specifiche,
  FAQ, manuale, guida installazione, privacy, sicurezza e scheda store.
- **EXE e installer 2.58.0 ricostruiti**; hash SHA-256 in `SHA256SUMS.txt`.

---

## [2.57.0] - 2026-11-02

### Added
- **Nuova interfaccia Batch**: la scheda **Sviluppo RAW** è stata rimossa.
  - anteprima **PRIMA / DOPO** integrata con decodifica singola e aggiornamento debounced;
  - correzioni rapide nella finestra di conversione;
  - pulsante **AVANZATE** con slider completi, curva tonale, split toning, nomi file, watermark e preset in una finestra separata;
  - anteprima grande ridimensionabile.
- **Wi-Fi FTP** (nuova scheda): server FTP integrato in un thread separato, IP locale automatico, porta **2121**, utente **camera**, password **1234**, scrittura completa nella cartella **Originali**.
  - sviluppo RAW con WB e matrice camera;
  - Fujifilm → **AAHD 12**, altri marchi → **AHD 3**;
  - ridimensionamento a **2000 px** lato lungo con Lanczos;
  - overlay nome file (sinistra) e copyright (destra) con testo bianco su bordo nero;
  - JPEG qualità **85** in **Anteprime_Cliente**;
  - interruttore ON/OFF con arresto sicuro (`server.close_all()`) e rilascio della porta.
- Dipendenze **pyftpdlib** e **opencv-python-headless**.
- **Smart Batch — ANALIZZA FILE**: analisi preventiva di tutti i RAW/JPEG della sorgente.
  - decodifica RAW a mezza risoluzione, con la stessa resa auto-bright del batch;
  - lettura del clipping direttamente dal sensore RAW, oltre all'istogramma dell'immagine;
  - misura di mediana, percentili, contrasto, saturazione, incarnati, rumore e ISO;
  - piano di correzione conservativo e diverso per ogni file;
  - finestra con stato **OK / CORREGGI / CRITICO**, motivo e valori suggeriti;
  - casella **Usa correzioni per file** per applicare o ignorare il piano.
- **Correzioni rapide** nella finestra di conversione Batch:
  - **CONTRASTO NATURALE**;
  - **SALVA LUCI**;
  - **COLORE PIÙ RICCO**;
  - **SOVRAESPOSTA**;
  - **SOTTOESPOSTA**;
  - **ANNULLA CORREZIONI**.
  - Le correzioni sono cumulative, aggiornano gli slider esistenti e sono reversibili in blocco.
- **Protezione luci** (`proteggi_luci`): curva di spalla che comprime le alte luci senza perdere il punto bianco. Non è un semplice abbassamento dell'esposizione.
- **Piano per file nel batch**: ogni file può usare i propri valori di esposizione, luci, ombre, bianchi, neri, contrasto, colore e denoise.
- **Avviso luci bruciate**: se il RAW/JPEG è completamente clippato, il dettaglio non è recuperabile.

### Changed
- `esegui_batch` accetta un dizionario di analisi per percorso e unisce impostazioni globali e correzioni del singolo file.
- La pipeline di tono applica `proteggi_luci` dopo luci/ombre/contrasto, prima della fase colore.
- Analisi e conversione restano separate: **ANALIZZA FILE non modifica mai gli originali**.

### Fixed
- **Vivacità selettiva**: la formula precedente avvicinava i canali al massimo e quindi **riduceva** la saturazione (un incarnato passava da 0,300 a 0,237 di crominanza). Ora la crominanza viene scalata attorno alla luminanza: i toni spenti si arricchiscono, quelli già saturi restano quasi invariati e la luminanza non cambia.
- **Protezione luci**: sostituita la curva con un innesto cubico di Hermite **C1**. Il punto di soglia (0,68) non produce più uno scalino di pendenza (artefatto di continuità ridotto di oltre 100 volte su un gradiente liscio), il bianco resta 1,0 e i toni sotto soglia restano identici.
- Con `vivacita = 0` e `proteggi_luci` disattivato l'output resta **pixel per pixel identico alla 2.56.0**; la resa predefinita cambia solo per la correzione della vivacità.

### Performance
- Analisi di 4 RAW Sony reali: circa **1,3 s** in parallelo.
- Analisi di 44 file misti (4 RAW + 40 JPEG): circa **3,7 s**.
- Batch di 4 RAW con piano per-file a 600 px, 4 processi: circa **5,9 s**, 4/4 OK.

### Documentation
- README, guida completa Markdown/HTML, note di rilascio, metadati, installer e version info aggiornati alla **2.57.0**.

---

## [2.56.0] - 2026-11-01

### Added
- **Ponte RAW rawpy/LibRaw**: WB e matrice colore della fotocamera attive per Sony, Canon, Nikon, Fujifilm, Panasonic, OM System e Leica.
- **Demosaic per marca**: AHD (qualità 3) per i sensori Bayer, AAHD (qualità 12) per Fujifilm X-Trans.
- **Rilevamento Fujifilm** tramite estensione `.raf` e intestazione `FUJIFILM` per i DNG/TIFF.
- **Uscita BGR**: la matrice decodificata è pronta per OpenCV; la pipeline fotografica interna la riporta a RGB per PIL/scikit-image.
- **Test multi-marca**: RAW reali Sony ARW, Canon CR3, Nikon NEF e Fujifilm RAF, oltre al batch confezionato in EXE.

### Changed
- Rimosso il fallback AMaZE/PPG/LINEAR: il ponte RAW usa AHD/AAHD con fallback automatico solo se la build LibRaw non supporta l'algoritmo richiesto.
- Il flag `use_camera_matrix` viene tentato esplicitamente; rawpy 0.27.1 non lo espone, quindi LibRaw usa il profilo camera predefinito con WB camera attivo.
- Documentazione, installer e metadati aggiornati alla **2.56.0**.

---

## [2.55.0] - 2026-10-27

### Added
- **Denoise ibrido ISO**: al guided filter si aggiunge **non-local means** applicato solo alle zone piatte (cieli, pareti, ombre). I dettagli strutturati restano affidati al coring, quindi la grana sparisce senza effetto plastica.
- **Nitidezza controllata**: maschera con soglia stimata sul rumore. La nitidezza non amplifica più la grana nelle aree uniformi.
- **Profilo predefinito qualità**: **3000 px**, JPEG **90**, denoise automatico **ON**, riduzione rumore **88/92**, nitidezza **0,9 / 0,9**.
- **Tethering multi-marca**: istruzioni per Canon, Nikon, Fujifilm, Panasonic, OM System e Leica tramite software del produttore + hot-folder. Sony conserva il controllo Wi-Fi diretto.

### Changed
- **RIMUOVI GRANA (AUTO ISO)** spostato subito sotto **PIÙ LUMINOSA** sia nel tab Batch sia nel tab Sviluppo RAW; è attivo di default.
- Tutti i preset ora usano denoise automatico, 3000 px (dove previsto), nitidezza controllata e nessuna grana sintetica di default.
- **PIÙ LUMINOSA**: limite più conservativo sulle ombre profonde, vividezza ridotta e rimosso il micro-contrasto finale che faceva riemergere la grana. L'esposizione resta applicata alla sola luminanza.
- Intestazione aggiornata a **Tethering multi-marca**.

### Fixed
- **Grana residua a 100%** dopo ridimensionamento e nitidezza: il nuovo ordine curva → denoise → nitidezza e la soglia sul rumore eliminano il residuo nelle zone piatte.
- **Notturni con PIÙ LUMINOSA**: l'esposizione automatica non spinge più al massimo le ombre, evitando immagini innaturalmente chiare e rumorose.
- **JPEG troppo grandi**: il profilo 3000 px / qualità 90 mantiene i file in genere tra 0,6 e 1,3 MB.

### Performance
- 4 RAW Sony A7S da 24 MP a **3000 px** con denoise automatico: **12,8 s** totali in batch, output **743 / 639 / 609 / 915 KB**.
- Conversione singola 3000 px: circa **8–9 s**; preset full-res con denoise non-locale: circa **40-45 s** per foto.
- Testata la qualità al 100% su pareti, statue e ritratti: texture reale conservata, grana piatta rimossa.

### Documentation
- Aggiornati README, guida completa Markdown/HTML, FAQ, note di rilascio, version info e installer per la **2.55.0**.

---

## [2.54.0] - 2026-10-27

### Added
- **RIMUOVI GRANA (AUTO ISO)**: un clic nel tab Batch e nel tab Sviluppo RAW
  - denoise in **Y/Cb/Cr** con guided filter: pulisce le zone piatte e conserva bordi e micro-textura
  - crominanza elaborata a meta' risoluzione (4x piu' veloce) e ricostruita con interpolazione lineare
  - forza adattata all'ISO del RAW (ISO 1000/2000/3200 testati), con possibilita' di regolare a mano
  - preset: luminanza 60, colore 70, nitidezza 1.25, raggio 1.2
- **PIU' LUMINOSA**: ora aumenta anche la **vividezza** (circa +15% di saturazione media), con esposizione applicata alla sola luminanza per non spostare i colori
- **GUIDA_COMPLETA.md** e **GUIDA_COMPLETA.html**: guida elementare a ogni funzione e impostazione, inclusa nell'installer e nel menu Start

### Changed
- Il RAW viene ridimensionato **prima** della pipeline: tono, colore, denoise e nitidezza lavorano sulla risoluzione finale
- Rimosse le conversioni CIE Lab: curva tonale e nitidezza lavorano direttamente sulla luminanza Y
- Batch: thread OpenMP/BLAS limitati a 1 per processo, per evitare oversubscription della CPU
- Numero di processi scelto in base alla RAM libera, con stima maggiore per originali 24-60 MP e denoise attivo
- JPEG salvato senza `optimize=True`: elimina l'errore libjpeg `Suspension not allowed here` / `broken data stream` nei batch paralleli

### Performance
- 4 RAW Sony A7S da 24 MP a 1920 px: **5,6 s** normali, **5,9 s** con denoise, **6,1 s** con PIU' LUMINOSA
- 4 RAW a risoluzione originale: **14,2 s** normali, **20,8 s** con denoise
- Nessun errore, nessun output corrotto e nessun file temporaneo residuo nei test

---

## [2.53.0] - 2026-10-27

### Added
- **Elaborazione multi-core**: conversione batch con `ProcessPoolExecutor` su tutti i core logici
  - numero di processi limitato automaticamente dalla RAM libera e dal numero di file
  - interruttore **USA TUTTI I CORE (N processi)** nel tab Batch, attivo di default
  - scrittura atomica (file temporaneo + `os.replace`), nessun output corrotto in caso di errore o annullamento
  - annullamento reattivo: i processi figli vengono terminati entro 0,2 s e i file `.tmp` residui vengono rimossi
  - misura su RAW Sony A7S 24 MP: 6 file da 67,6 s a 22,1 s (3,06x); 12 file in 39,8 s
- Modalita' di test `--batch-test <sorgente> <cartella>` per verificare il batch parallelo da riga di comando

### Fixed
- **Salvataggio JPEG**: alcune immagini facevano fallire `optimize=True` con `OSError: broken data stream`; ora il salvataggio riprova automaticamente senza ottimizzazione
- **Logo corrotto o illeggibile**: non blocca piu' la conversione (viene ignorato con avviso nel Log)
- **PIÙ LUMINOSA**: nessuna divisione per zero sulle immagini completamente bianche; le immagini gia' ottimali restano invariate
- **EXIF**: orientamento corretto (`Orientation = 1`) su RAW e JPEG; testato su ARW reale (Make, ISO, orientamento)
- **Configurazione**: tutti i valori numerici vengono ripuliti e limitati; un JSON corrotto o incompleto non blocca piu' la conversione; ripristino completo di checkbox, campi e cloud
- **Nomi duplicati nel batch**: due file con lo stesso nome non scrivono mai sullo stesso output; "Sovrascrivi" sostituisce i file esistenti ma non due lavori dello stesso batch
- **Nomi generati** (`mantieni_nomi` disattivo): usano correttamente `IMG_0001`, `IMG_0002`, … invece del nome sorgente
- **Hot-folder**: elabora anche JPEG/PNG/TIFF/WEBP, attende la fine della scrittura, gestisce i file spostati e ignora la propria cartella di output e i file `_PRO`
- **Download Sony**: nomi file univoci, nessuna sovrascrittura
- **Formati**: normalizzati `JPG → JPEG` e `TIF → TIFF`; un formato sconosciuto ripiega su JPEG
- **Percorsi duplicati**: la lista sorgente con `;` viene deduplicata e la cartella di output esclusa dalla ricerca ricorsiva
- **Cartella di output superiore alla sorgente**: non esclude piu' tutti i file (l'esclusione scatta solo se l'output e' dentro la sorgente)
- **Protezione originali**: se il percorso di output coincide con il file sorgente, la conversione viene rifiutata senza sovrascrivere nulla
- **Immagini minuscole** (1x1, 2x2, 1x200): pipeline, watermark e logo senza errori
- **Preset**: sincronizza anche la casella EXIF
- **Cloud**: Google Drive, Meta e SwissTransfer sono chiaramente indicati come non attivi; Telegram e Dropbox restano operativi

### Changed
- Spazio colore fissato a **sRGB** (profilo ICC incorporato), coerente con l'output reale; rimosse le opzioni Adobe RGB/ProPhoto non implementate
- **Tab Batch a due colonne**: tutte le impostazioni, i preset e i comandi sono visibili senza scorrimento anche a 1024x720
- Intestazione compatta e sempre leggibile: `v2.53.0 | LibRaw | Multi-core | Tethering & Cloud`

---

## [2.52.1] - 2026-10-26

### Fixed
- **Conversione RAW non funzionante**: la libreria inclusa non supporta l'algoritmo AMAZE e ogni file terminava con `NotSupportedError`. Ora il programma prova AMAZE, poi AHD, PPG e LINEAR, memorizzando quello disponibile
- Aggiunta modalita' di test da riga di comando (`--converti-test`) per verificare la conversione senza aprire la finestra

---

## [2.52.0] - 2026-10-26

### Added
- **PIÙ LUMINOSA (BETA)**: correzione automatica dell'esposizione, attivabile nel tab Batch e nel tab Sviluppo RAW
  - schiarisce le foto scure portando la luminosità mediana verso il centro
  - riduce e comprime le alte luci delle foto troppo esposte
  - lascia invariate le foto gia' bilanciate
  - ginocchio morbido per non bruciare i bianchi; LUT a 256 livelli (circa 0,6 s su 24 MP)

---

## [2.51.4] - 2026-10-26

### Added
- **Batch**: il lato lungo si sceglie da misure pronte in ordine crescente (640, 800, 1024, 1200, 1600, 1920, 2048, 2560, 3000, 4000, 6000, Originale)
- La misura attiva e' evidenziata in verde; resta possibile scrivere un valore personalizzato

---

## [2.51.3] - 2026-10-26

### Fixed
- **Stato "connessa ma scatto non disponibile"**: se la A7S resta in uno stato intermedio, il programma esegue un ciclo `stopRecMode`/`startRecMode` e riattiva lo scatto remoto
- `SCATTA E SCARICA` verifica e riattiva la modalita' remota prima di scattare, invece di fallire
- Etichetta Sony distingue "pronta" da "raggiungibile ma non pronta"
- Connessione automatica all'avvio quando il PC e' gia' sulla rete `192.168.122.x`

### Added
- Log su file in `Desktop\franchetti_log.txt` per diagnosticare i problemi

---

## [2.51.2] - 2026-10-26

### Fixed
- **Connessione Sony A7S**: l'indirizzo dell'API non e' piu' fisso sulla porta 10000; viene letto dalla descrizione SSDP della fotocamera (sulla A7S e' `http://192.168.122.1:8080/sony`)
- Chiamate API compatibili sia con il servizio `system` sia con `camera` (la A7S non espone `system`)
- Dopo `startRecMode` il programma attende che la fotocamera sia pronta prima di dichiarare la connessione riuscita
- Aggiornamento dell'etichetta di stato Sony dal thread corretto

### Verified
- Test reale su Sony A7S (Smart Remote Control SR/4.30): connessione, scatto e download JPEG funzionanti

---

## [2.51.1] - 2026-10-26

### Added
- Pulsante **DIAGNOSI** nel tab Tethering: verifica IP del PC, rete 192.168.122.x, porta API 10000 e risposta della fotocamera, salvando il report in `Desktop\sony_diagnosi.txt`
- Diagnosi automatica quando la connessione Sony fallisce

### Fixed
- Connessione Sony: prova prima l'indirizzo diretto 192.168.122.1 e solo dopo SSDP, con messaggi di errore chiari

---

## [2.51.0] - 2026-10-26

### Added
- **Sony Wi-Fi tethering (Camera Remote API)**: ricerca SSDP della fotocamera, connessione all'API su porta 10000, comando di scatto e download immediato di JPEG/RAW
- Pulsanti **CONNETTI FOTOCAMERA** e **SCATTA E SCARICA** con log dettagliato
- Istruzioni integrate per Sony A7S (app Smart Remote Control + rete Wi-Fi DIRECT)
- I file scaricati vengono elaborati automaticamente dalla pipeline hot-folder

### Changed
- Tab Tethering: etichette corrette ("AVVIA MONITORAGGIO CARTELLA") e note esplicative sui limiti del Wi-Fi Sony
- Intestazione del programma con la dicitura sulle recensioni

### Fixed
- Finestra non piu tagliata: scaling DPI corretto e dimensionamento sull'area di lavoro di Windows
- Barra azioni e barra di stato sempre visibili

---

## [2.50.1] - 2025-01-25

### Added
- **Major architecture overhaul**: Complete rewrite with CIE L*a*b* color space processing pipeline
- **Advanced image engine**: Sigmoidal contrast curves, selective vibrance, unsharp masking in Lab space
- **Enterprise-grade tethering**: Wi-Fi hot-folder monitoring via Watchdog with 1.5s buffer
- **Multi-channel cloud dispatch**: Simultaneous upload to Telegram, Google Drive, Meta (Instagram/Facebook)
- **Watermark system**: Proportional logo scaling (15% long edge), configurable opacity, alpha compositing
- **EXIF preservation**: Binary EXIF extraction with orientation correction
- **Dark-mode Enterprise GUI**: CustomTkinter dual-column layout with live parameter sliders
- **Real-time log console**: Timestamped visual feedback for all operations

### Changed
- **Version numbering**: Switched to semantic v2.50.1 (Major.Minor.Patch)
- **Color processing**: Moved from basic RGB to CIE L*a*b* for perceptually uniform adjustments
- **Sharpening**: Now operates on L-channel only (no color halos/artifacts)
- **Distribution**: Single portable .exe (~23 MB) with embedded ICC profile

### Technical
- Python 3.12+, CustomTkinter, rawpy (LibRaw/AMaZE), scikit-image (Lab processing)
- Thread-safe Watchdog observer for background Wi-Fi tethering
- REST API integrations: Telegram Bot API, Google Drive API v3, Meta Graph API
- PyInstaller 6.x build with version metadata embedding

---

## [1.0.0] - 2024-09-18

### Added
- **Initial public release**
- **RAW format support**: 25+ formats (ARW, CR2, CR3, NEF, RAF, ORF, RW2, DNG, PEF, SRW, X3F, 3FR, FFF, RAW, RWL, DCR, K25, KDC, MOS, MRW, NRW)
- **Batch conversion engine** with recursive folder scanning
- **Lanczos high-quality resampling** for downscaling
- **Configurable JPEG quality** (50–100)
- **Copyright watermark system**:
  - Custom Unicode text support
  - Font size 8–48 pt
  - Bottom-right positioning with 1% margin
  - White text (80% opacity) + black shadow for universal readability
- **File naming options**:
  - Preserve original filenames
  - Custom prefix support
  - Auto-collision handling (`_1`, `_2`…)
- **Modern Windows 10/11 GUI** (tkinter/ttk):
  - Drag-and-drop inspired file selection
  - Real-time progress bar with percentage
  - Color-coded logging (success/error/info/warning)
  - Cancellable operations
- **Portable single-executable distribution** (32 MB)
- **Multi-threaded processing** — GUI remains responsive
- **No-install, no-registry, no-telemetry** design

### Technical
- Built with Python 3.12, PyInstaller 6.22
- Bundled dependencies: rawpy 0.27, Pillow 12.3, NumPy 2.5
- LibRaw 0.21+ for RAW decoding
- Thread-safe queue-based progress reporting

---

## [Unreleased] - Planned for v1.1

### Planned Features
- **Mirror folder structure** output option
- **EXIF preservation** (GPS, camera settings, orientation)
- **Color profile handling** (sRGB/Adobe RGB embedding)
- **Before/after preview pane** in GUI
- **Command-line interface** for automation
- **Preset profiles** (Web, Print, Archive, Social)
- **Multi-language support** (IT, EN, ES, FR, DE)
- **Custom watermark position** (9-point grid)
- **Watermark opacity slider**
- **Output format options** (JPEG, PNG, WebP)
- **Recursive progress estimation** for large folders

### Under Consideration
- **Video thumbnail extraction** (MP4, MOV → JPEG)
- **Sidecar XMP support** for non-destructive workflows
- **Shell extension** (right-click "Convert with Franchetti")
- **Auto-orient from EXIF** before watermark

---

## Version History Summary

| Version | Date | Type | Key Changes |
|---------|------|------|-------------|
| 2.50.1 | 2025-01-25 | Major | CIE Lab pipeline, tethering, cloud dispatch, watermark, EXIF |
| 1.0.0 | 2024-09-18 | Major | Initial release |
| 1.1.0 | TBD | Minor | EXIF, mirror output, presets, CLI |
| 1.2.0 | TBD | Minor | Preview, i18n, watermark positions |
| 2.0.0 | TBD | Major | Video, shell extension, XMP |

---

## Release Checklist (per version)

- [ ] Update version in `main.py`, `build_exe.py`, `version_info.txt`, `docs/index.html`
- [ ] Update CHANGELOG.md
- [ ] Run full test suite (manual + automated)
- [ ] Build signed executable
- [ ] Verify on clean Windows 10/11 VMs
- [ ] Create GitHub Release with artifacts
- [ ] Update uptodown.dev / FileCR / Itch.io listings
- [ ] Announce on channels

---

## Migration Guide

### From No Previous Version (Fresh Install)
Simply download and run `FranchettiRawConverterPro.exe`. No migration needed.

### Future Versions
Settings are stored in memory only (no config file). No migration required between versions.

---

## Deprecation Policy

- **Major versions** (x.0.0): May break CLI arguments, config formats
- **Minor versions** (x.y.0): Backward compatible, new features only
- **Patch versions** (x.y.z): Bug fixes only, fully compatible

Minimum support: **2 major versions** (current + previous).