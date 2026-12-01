# Guida completa a Franchetti Raw Converter Pro

**Versione 2.59.0 - Windows 10/11 - Italiano e inglese**

Questa guida spiega, in modo semplice, **tutte le funzioni** del programma e indica le impostazioni consigliate per ottenere foto pulite, naturali e nitide. Non serve essere esperti: basta seguire i passaggi.

> **Regola d'oro:** il programma **non modifica mai i file originali**. Lavora sempre su una copia e scrive i risultati nella cartella di destinazione. Tieni comunque un backup delle foto importanti.

---

## Indice

1. [Primi passi in 2 minuti](#1-primi-passi-in-2-minuti)
2. [Come è fatta la finestra](#2-come-e-fatta-la-finestra)
3. [Scheda Batch: conversione di tante foto](#3-scheda-batch-conversione-di-tante-foto)
4. [Scheda Batch: anteprima e regolazioni avanzate](#4-scheda-batch-anteprima-e-regolazioni-avanzate)
5. [Scheda Wi-Fi FTP](#5-scheda-wi-fi-ftp)
6. [Scheda Tethering & Cloud](#6-scheda-tethering-cloud)
7. [Scheda Log: messaggi ed errori](#7-scheda-log-messaggi-ed-errori)
8. [Impostazioni consigliate per tipo di foto](#8-impostazioni-consigliate-per-tipo-di-foto)
9. [Flussi di lavoro pronti all'uso](#9-flussi-di-lavoro-pronti-alluso)
10. [Domande frequenti e soluzione problemi](#10-domande-frequenti-e-soluzione-problemi)
11. [Glossario semplice](#11-glossario-semplice)
12. [Scheda riassuntiva da stampare](#12-scheda-riassuntiva-da-stampare)

---

## 1. Primi passi in 2 minuti

1. **Apri il programma.**
2. Nella scheda **Batch**, premi **Seleziona cartella** e scegli la cartella che contiene i file RAW (oppure **Seleziona file RAW** per scegliere solo alcuni file).
3. Premi **Sfoglia** accanto a **Cartella output** e scegli una cartella **diversa** da quella delle foto originali.
4. Controlla **Lato max (px)**, **Qualità**, **Formato** e, se vuoi, attiva **PIÙ LUMINOSA** e **RIMUOVI GRANA (AUTO ISO)**.
5. Premi **AVVIA CONVERSIONE BATCH**. Attendi la fine e premi **Apri cartella output**.

Per una prova sicura: usa prima **5–10 foto** in una cartella di prova, guarda i risultati, poi lancia il gruppo completo.

---

## 2. Come è fatta la finestra

La finestra ha quattro schede:

| Scheda | A cosa serve |
|---|---|
| **Batch** | Converte una o centinaia di foto in JPEG, PNG, TIFF o WebP. Contiene l'anteprima **PRIMA / DOPO**, le correzioni rapide e il pannello **PRESTAZIONI** con benchmark e stima. È la scheda principale. |
| **Wi-Fi FTP** | Accende il server FTP integrato: la fotocamera invia gli scatti e il programma prepara anteprime cliente a 2000 px, metadati copyright e **galleria HTML** per sessione. |
| **Tethering & Cloud** | Monitora una cartella per Canon, Nikon, Fujifilm, Panasonic, OM System, Leica e altre marche; per Sony è disponibile anche il controllo Wi-Fi diretto. Invia i risultati a Telegram o Dropbox. |
| **Log** | Mostra cosa sta facendo il programma e permette di salvare il registro. |

Il pulsante **AVANZATE** nella scheda Batch apre una **finestra separata** con tutti gli slider, la curva tonale, lo split toning, i nomi file, il watermark e i preset.

In basso c'è la **barra di stato**: a sinistra il messaggio corrente, a destra il percorso della cartella di output. In fondo alla scheda Batch ci sono i pulsanti di avvio, annullamento, avanzamento e apertura della cartella.

> **Anteprima dal vivo:** le regolazioni si vedono subito nell'anteprima **PRIMA / DOPO**. L'anteprima decodifica il RAW una sola volta e lavora su una copia ridotta: l'originale non viene mai modificato.

---

## 3. Scheda Batch: conversione di tante foto

### 3.1 Sorgente

- **File / Cartella:** mostra cosa stai convertendo.
- **Seleziona cartella:** converte tutti i file supportati nella cartella scelta.
- **Seleziona file RAW:** converte solo i file che selezioni. Puoi selezionare più file con `Ctrl` o `Maiusc`.
- **Sottocartelle:** se è attivo, il programma entra anche nelle sottocartelle. La cartella di output viene esclusa automaticamente per evitare di rielaborare i risultati.
- Puoi anche scrivere più percorsi nel campo, separati da punto e virgola (`;`).

**Formati accettati:** RAW di Sony, Canon, Nikon, Fujifilm, Olympus/OM System, Panasonic, Pentax, Samsung, Sigma, Hasselblad, Phase One e altri (`.arw`, `.cr2`, `.cr3`, `.nef`, `.raf`, `.dng`, `.orf`, `.rw2`, ecc.) e immagini già pronte (`.jpg`, `.jpeg`, `.png`, `.tif`, `.tiff`, `.bmp`, `.webp`).

**Consiglio:** se nella cartella ci sono anche vecchi JPEG, il programma li convertirà come immagini normali. Per un batch di soli RAW, seleziona i file RAW oppure usa una cartella dedicata.

### 3.2 Destinazione

- **Cartella output:** dove vengono salvate le foto finite.
- **Regola:** usa una cartella **diversa** dalla sorgente. È più sicuro e rende immediato capire quali file sono nuovi.
- **Apri cartella output:** apre Esplora file nella destinazione.

### 3.3 Dimensioni e formato

#### Lato max (px)

Il programma ridimensiona la foto **prima** di applicare contrasto, colore, nitidezza e riduzione grana. Così è molto più veloce e il risultato è ottimizzato per la dimensione finale.

| Pulsante | Uso tipico |
|---|---|
| **640** | Anteprime, miniature, siti molto leggeri |
| **800** | Blog, vecchi schermi, immagini piccole |
| **1024** | Web veloce, documenti, presentazioni |
| **1200** | Siti web, gallery leggere |
| **1600** | Web di qualità, social ad alta risoluzione |
| **1920** | Web classico, Full HD, file molto leggeri |
| **2048** | Social molto definiti, schermi 2K |
| **2560** | Monitor 2K/4K, stampe piccole |
| **3000** | **Impostazione predefinita consigliata**: dettaglio, ingrandimenti, ritratti e stampe 20×30 cm |
| **4000** | Stampe grandi, archival leggero |
| **6000** | Massima qualità per stampe molto grandi |
| **Originale** | Nessun ridimensionamento: usa la risoluzione nativa del RAW |

Puoi anche scrivere un valore personalizzato nel campo. **0** significa **Originale**.

> Il programma **non ingrandisce** mai una foto oltre la sua risoluzione originale: se scrivi un valore più grande, l'immagine resta alla dimensione nativa.

**Profilo predefinito v2.58.0:** **3000 px**, **JPEG qualità 90**, **RIMUOVI GRANA (AUTO ISO) attivo**, riduzione rumore **88/92** e nitidezza **0,9 / 0,9**. È il compromesso scelto per avere ingrandimenti puliti e dettagliati con JPEG intorno a 0,6–1,3 MB. Se ti servono file ancora più piccoli, scegli 1920–2048 px; per la stampa usa Originale e TIFF.

#### Qualità

- Valore da **1 a 100**.
- **JPEG:** **90 è il default** e il miglior compromesso per web, clienti e ingrandimenti; 85 per file più leggeri; 95 per stampe e consegne; 100 è il massimo ma il file è molto più grande e non sempre si vede la differenza.
- **WebP:** usa gli stessi valori; 80–90 è di solito più che sufficiente.
- **PNG e TIFF:** la qualità non si applica; PNG è senza perdita (file grandi), TIFF usa compressione LZW senza perdita.

**Consiglio:** non usare qualità 100 per tutte le foto del web. Qualità **90** è il miglior compromesso tra dettaglio, peso e compatibilità.

#### Formato

| Formato | Quando usarlo | Attenzione |
|---|---|---|
| **JPEG** | Web, social, consegna al cliente, condivisione | Perdita leggera; non riaprire e risalvare molte volte |
| **PNG** | Grafica, schermate, immagini con testi | File molto grandi; non serve per normali foto RAW |
| **TIFF** | Archiviazione, stampa professionale, post-produzione | File molto grandi; compressione LZW senza perdita |
| **WEBP** | Siti web moderni, immagini leggere | Meno compatibile con programmi molto vecchi |

#### Spazio colore

È fissato a **sRGB**, lo standard più compatibile con web, social, Windows e laboratori di stampa. Non è un'impostazione da cambiare.

#### WB fotocamera

Se è attivo, usa il bilanciamento del bianco impostato nella fotocamera al momento dello scatto. È la scelta giusta nella maggior parte dei casi.

- **Attivo:** colori fedeli allo scatto originale.
- **Disattivo:** il programma usa un bilanciamento neutro; utile solo se vuoi ripartire da zero.

#### Preserva EXIF

Salva nel JPEG i dati di scatto: data, fotocamera, obiettivo, ISO, tempi, diaframma, GPS e orientamento. È consigliato **attivo**.

> L'EXIF viene inserito nei **JPEG**. PNG, TIFF e WebP non ricevono gli stessi metadati in questa versione.

#### PIÙ LUMINOSA (BETA)

È un intervento automatico e conservativo:

- schiarisce le foto scure con un limite intelligente: evita di trasformare una notte in giorno e di far esplodere la grana nelle ombre profonde;
- recupera le alte luci solo quando sono realmente bruciate;
- aggiunge **vividezza** ai colori spenti (circa +8–13%);
- lascia invariati i bianchi e i neri assoluti e i grigi neutri già esposti correttamente;
- **non applica più un secondo micro-contrasto**: la nitidezza arriva dopo il denoise, con una soglia che protegge le zone piatte.

**Quando attivarla:** foto scure, controluce, interni, giornate nuvolose, foto da smartphone o RAW sottoesposti.

**Quando evitarla:** foto già esposte bene, still life con colori delicati, foto bianco e nero, immagini in cui vuoi mantenere l'atmosfera scura.

> Se la foto è molto scura, PIÙ LUMINOSA la schiarisce ma non recupera un'esposizione impossibile. Per i notturni è spesso meglio lasciarla spenta e usare **Esposizione**, **Ombre** e **RIMUOVI GRANA**.

> Non è un miracolo: se la foto è completamente nera o bruciata, non può recuperare ciò che non c'è. In quel caso usa le regolazioni manuali di **Esposizione**, **Ombre** e **Luci**.

#### USA TUTTI I CORE

Il programma usa tutti i processori disponibili e riduce automaticamente il numero di processi se la RAM libera non basta. È consigliato **attivo**.

Se il computer ha poca RAM o stai convertendo RAW da 50–60 MP, il programma può usare meno processi: è una protezione, non un errore. Con 16 GB di RAM e molti file, lascia attiva l'opzione e chiudi altri programmi pesanti.

### 3.4 Nomi file e sovrascrittura

- **Mantieni nome originale:** `FOTO (12).ARW` diventa `FOTO (12).jpg`.
- **Disattivato:** usa un nome progressivo, per esempio `IMG_0001.jpg`, `IMG_0002.jpg`.
- **Prefisso:** testo aggiunto prima del nome, per esempio `FRC_`.
- **Suffisso:** testo aggiunto dopo il nome, per esempio `_web`.
- **Se esiste:**
  - **Rinomina:** non sovrascrive; aggiunge `_1`, `_2`, ecc.
  - **Sovrascrivi:** sostituisce il file già presente.
  - **Salta:** non converte il file e lo conta tra i saltati.

**Consiglio:** per il web usa **Rinomina** o **Salta**; per rigenerare una consegna usa **Sovrascrivi**. Evita di sovrascrivere per sbaglio il lavoro di un'altra persona.

Se due file di sottocartelle diverse hanno lo stesso nome, il programma li rinomina automaticamente per non farli scontrare. Non ci saranno due processi che scrivono lo stesso file.

### 3.5 Watermark

- **Applica testo:** attiva o disattiva la scritta.
- **Testo watermark:** il testo da imprimere, per esempio `© Mario Rossi 2026`.
- **Font (px):** dimensione del testo. 12–18 per foto 1920 px; 24–40 per foto 3000–6000 px. Il valore è in pixel, non in punti.
- **Posizione:** basso a destra, basso a sinistra, alto a destra, alto a sinistra, centro.
- **Logo PNG:** carica un'immagine PNG con trasparenza. Il logo viene ridimensionato al 15% del lato lungo e posizionato nella stessa posizione del testo.
- **Carica:** sceglie il file PNG del logo.

**Consiglio:** il watermark deve essere discreto. Per il web usa testo 14–18 px e opacità visibile ma non invadente. Per il logo usa un PNG pulito, senza sfondo bianco. Se il logo ha già il testo, non aggiungere anche il testo del watermark.

### 3.6 Preset e configurazione

Il menu **Preset** imposta in un colpo solo dimensione, qualità, formato e regolazioni di sviluppo. Puoi comunque modificare i valori dopo.

| Preset | Cosa imposta |
|---|---|
| **Personalizzato** | Non cambia nulla: usi le tue impostazioni |
| **Web / Social** | 2048 px, JPEG 90, contrasto 0,30, vivacità 0,35, nitidezza 0,8 raggio 0,8, chiarezza 0,08, dehaze 0,02, denoise 88/92 |
| **Stampa Fine Art** | Originale, TIFF, qualità 100, contrasto 0,22, vivacità 0,25, nitidezza 0,7 raggio 1,0, chiarezza 0,06, denoise 88/92 |
| **Archivio JPEG** | Originale, JPEG 95, contrasto 0,18, vivacità 0,20, nitidezza 0,6 raggio 1,0, denoise 88/92, EXIF attivo |
| **Ritratto** | 3000 px, JPEG 92, contrasto 0,22, vivacità 0,20, saturazione 0,97, chiarezza 0,02, ombre +6, luci −4, nitidezza 0,8 raggio 0,9, denoise 88/92 |
| **Paesaggio** | 3000 px, JPEG 92, contrasto 0,35, vivacità 0,35, chiarezza 0,15, dehaze 0,08, nitidezza 1,0 raggio 1,0, verdi +8, blu +6, denoise 88/92 |
| **Bianco e Nero** | 3000 px, JPEG 92, saturazione 0, contrasto 0,38, chiarezza 0,15, nitidezza 0,9 raggio 0,9, grana 0, denoise 88/92 |

> I preset **non** sono vincolanti. Dopo averli applicati puoi spostare gli slider. Tutti i preset v2.58.1 attivano **RIMUOVI GRANA (AUTO ISO)** e una nitidezza controllata: il pulsante può essere disattivato, ma il profilo pulito è già pronto.

**Salva config** e **Carica config** salvano e rileggono tutti i parametri in un file JSON. Sono utili per conservare il tuo stile di sviluppo.

> **Privacy:** il file di configurazione può contenere anche token di Telegram/Dropbox e percorsi del computer. Conservalo in un posto sicuro e non condividerlo.

#### Preset portabili `.frcpreset`

Un preset è un file JSON leggibile con nome, autore, descrizione, tag e una sezione `look`. Può avere anche una sezione `output` facoltativa con formato, lato lungo, qualità ed EXIF. **Non** contiene percorsi, cartelle, token cloud, FTP o copyright: applicarlo non cambia mai il flusso di lavoro e non tocca gli originali.

- **Salva preset:** salva il look corrente. Puoi scegliere se includere anche formato e dimensioni.
- **Importa:** accetta un file `.frcpreset`, un `manifest.json` o un pacchetto ZIP.
- **Esporta:** crea un file da condividere.
- **Elimina:** rimuove solo i preset personali, mai quelli integrati.
- **Apri cartella preset:** apre la cartella dati dell'utente.

I pacchetti usano un `manifest.json` con il checksum **SHA-256** di ogni file. Se un checksum non corrisponde, il file viene rifiutato. L'importazione è sempre manuale: il programma non scarica nulla da solo. Un pack di esempio è in `presets_pack/`.

#### Import XMP (beta)

**Importa XMP (beta)** legge i preset Lightroom `.xmp` e ne mappa una parte: esposizione, luci, ombre, bianchi, neri, contrasto, vivacità, saturazione, chiarezza, dehaze, denoise, nitidezza, vignettatura, grana, saturazione selettiva e split toning.

Restano fuori profili camera, curve puntuali, texture e film simulation. La mappatura è parziale e l'app lo dichiara prima di applicare il preset: non aspettarti una resa identica a Lightroom.

#### LUT 3D `.cube`

In **AVANZATE → CURVA TONALE E SPLIT TONING** puoi scegliere una LUT 3D `.cube`, regolarne l'intensità e rimuoverla. La LUT viene applicata con interpolazione trilineare, a blocchi, per non consumare memoria sulle foto grandi. Il percorso della LUT **non** viene salvato nei preset: un preset resta un file di dati, non un riferimento a un file del computer.

#### Lingua dell'interfaccia

In fondo a **AVANZATE**, sotto i preset, c'è **Lingua / Language** con due scelte: **Italiano** ed **English**. Il cambio si applica al **riavvio** del programma: è una scelta voluta, così l'interfaccia non si ricostruisce mentre stai lavorando.

Al primo avvio la lingua segue Windows: un Windows italiano apre il programma in italiano, qualsiasi altra lingua lo apre in inglese. La scelta viene salvata in `%APPDATA%\FranchettiRawConverterPro\impostazioni.json` e non contiene percorsi, nomi di foto o credenziali: solo la lingua.

> I valori interni restano gli stessi: un preset salvato in italiano si applica anche con l'interfaccia inglese, e viceversa.

### 3.7 Barra delle azioni

- **AVVIA CONVERSIONE BATCH:** avvia il lavoro con le impostazioni correnti.
- **ANNULLA:** interrompe il batch e rimuove i file parziali. I file già completati restano.
- **ANALIZZA FILE:** legge tutti i file e prepara un piano di correzione per ogni foto, senza modificare gli originali.
- **Usa correzioni per file:** applica i suggerimenti dell'analisi al posto delle sole impostazioni globali. Se è disattivata, il batch si comporta come nelle versioni precedenti.
- **RIMUOVI GRANA (AUTO ISO):** attiva o disattiva il preset intelligente di riduzione rumore. È **attivo di default** e si trova subito sotto **PIÙ LUMINOSA**. Quando è attivo diventa verde e mostra **GRANA RIMOSSA (AUTO ISO)**.
- **Barra di avanzamento:** mostra quanti file sono stati elaborati, quanti sono riusciti, quanti hanno avuto errori e quanti sono stati saltati. Durante il lavoro mostra anche **file/min** ed **ETA**, cioè il tempo rimanente stimato.
- **Apri cartella output:** apre la destinazione.

Se un file è corrotto o non supportato, il programma lo segnala e **continua con gli altri**. Un errore non blocca l'intero batch.

### 3.8 ANALIZZA FILE: Smart Batch

**ANALIZZA FILE** è il flusso consigliato per batch misti: matrimoni, reportage, eventi, viaggi e cartelle con foto scattate in condizioni diverse.

1. Seleziona la cartella o i file.
2. Premi **ANALIZZA FILE**. Il programma non converte e non modifica nulla.
3. Attendi la finestra con la tabella: ogni file ha stato **OK**, **CORREGGI**, **CRITICO** o **ERRORE**.
4. Controlla il motivo e i valori suggeriti: esposizione, luci, ombre, contrasto, colore e denoise.
5. Se sei d'accordo, lascia attiva **Usa correzioni per file** e premi **AVVIA CONVERSIONE BATCH**.
6. Se vuoi usare solo le impostazioni globali, deseleziona **Usa correzioni per file**.

L'analisi usa una decodifica RAW a mezza risoluzione e legge il clipping direttamente dal sensore quando disponibile. Le correzioni sono conservative: meglio un intervento piccolo e naturale che un'immagine artificiale.

> **Limite importante:** se il RAW o il JPEG è completamente bruciato, il dettaglio non esiste più. La protezione luci comprime le alte luci ancora presenti, ma non può ricostruire pixel già saturi.

### 3.9 PRESTAZIONI: usare i core nel modo giusto

Il pulsante **PRESTAZIONI**, sotto **USA TUTTI I CORE**, apre una finestra che legge dal computer:

- **core fisici** e **core logici**;
- **RAM libera**;
- profilo scelto e numero di processi.

#### I tre profili

| Profilo | Cosa cambia | Quando sceglierlo |
|---|---|---|
| **Veloce** | usa tutti i core logici; denoise e nitidezza più leggeri | anteprime, social, consegne rapide |
| **Bilanciato** | usa i core fisici; denoise e nitidezza predefiniti | uso quotidiano |
| **Massima qualità** | usa i core fisici; denoise e nitidezza più curati | stampe, archivio, lavori finiti |

I profili **non sono cosmetici**: cambiano davvero il numero di processi e l'intensità di denoise e nitidezza.

#### Numero di processi

Di default è **automatico**: il programma calcola quanti processi possono lavorare bene con la RAM disponibile. Lo slider permette di forzare un numero diverso.

Il batch non avvia più un pool multi-processo per pochi file leggeri: se il lavoro stimato è piccolo, i file vengono elaborati **in sequenza**, che è più veloce. Se scegli tu il numero di processi, la tua scelta ha la precedenza.

#### Benchmark e stima

1. Apri **PRESTAZIONI**.
2. Premi **BENCHMARK SUI MIEI FILE**.
3. Il programma elabora **1–2 file reali** in una cartella temporanea: gli originali vengono solo letti.
4. Ottieni il tempo medio per file, i **file/min** e la **stima** per il batch selezionato.

La stima è indicativa: file più pesanti, denoise elevato o risoluzione originale richiedono più tempo. Durante il batch la barra aggiorna **file/min** ed **ETA** sul lavoro già completato.

---

## 4. Scheda Batch: anteprima e regolazioni avanzate

Queste regolazioni si applicano a tutte le foto del batch. Sono pensate per un risultato naturale: meglio poco e buono che troppo e artificiale.

#### Correzioni rapide Smart Batch

La scheda **CORREZIONI RAPIDE** è nella finestra di conversione **Batch**, sotto l'anteprima. I pulsanti non creano impostazioni nascoste: spostano gli slider della finestra **AVANZATE**, così puoi controllare e modificare ogni valore.

| Pulsante | Cosa cambia | Quando usarlo |
|---|---|---|
| **CONTRASTO NATURALE** | Contrasto, chiarezza, neri e bianchi | Foto piatte, nuvolose, senza profondità |
| **SALVA LUCI** | Attiva la protezione luci e riduce luci/bianchi | Cielo bianco, finestre, vestiti chiari, controluce |
| **COLORE PIÙ RICCO** | Vivacità, saturazione e canali HSL | Colori spenti, autunno, tramonti, mare |
| **SOVRAESPOSTA** | Esposizione e luci più basse | Foto troppo chiare o con alte luci critiche |
| **SOTTOESPOSTA** | Esposizione, ombre e neri più alti | Foto scure, interni, notturni |
| **ANNULLA CORREZIONI** | Ripristina i valori precedenti | Dopo una o più correzioni rapide |

Le correzioni sono **cumulative**: puoi premere più pulsanti di seguito. **ANNULLA CORREZIONI** riporta tutti i valori a prima della prima correzione rapida.

**Protezione luci:** quando **SALVA LUCI** è attivo, il pulsante diventa verde e la voce **Proteggi luci attivo** è selezionata. La curva comprime la spalla delle alte luci e mantiene il bianco pieno; non è un semplice abbassamento dell'esposizione.

> **Correzione 2.57.0:** la **Vivacità selettiva** ora aumenta davvero la crominanza dei toni spenti scalando i canali attorno alla luminanza. Nelle versioni precedenti la formula avvicinava i canali al massimo e finiva per desaturare. Con vivacità a 0 la resa resta identica alla 2.56.0.

### 4.1 PIÙ LUMINOSA (BETA)

Lo stesso interruttore della scheda Batch. È un'elaborazione automatica dell'esposizione e della vividezza. Attivalo qui o nella scheda Batch: è condiviso.

### 4.2 Esposizione e bilanciamento

| Controllo | Intervallo | Cosa fa | Consiglio |
|---|---|---|---|
| **Esposizione (EV)** | -3,00 … +3,00 | Schiarisce o scurisce l'intera foto | +0,3 per foto un po' scure; -0,3 per foto chiare |
| **Temperatura** | -100 … +100 | Rende la foto più blu (negativo) o più calda/arancione (positivo) | +5…+15 per interni caldi; -5…-15 per ombre blu |
| **Tinta (verde/magenta)** | -100 … +100 | Corregge le dominanti verdi o magenta | Piccoli valori, ±5…±10 |

> La temperatura non è in Kelvin: è un valore **relativo**. Serve a correggere l'atmosfera, non a impostare i gradi esatti.

### 4.3 Toni

| Controllo | Intervallo | Cosa fa | Consiglio |
|---|---|---|---|
| **Luci** | -100 … +100 | Recupera o schiarisce le zone chiare | -10…-25 per cieli e finestre |
| **Ombre** | -100 … +100 | Apre o chiude le zone scure | +10…+25 per dettagli nei neri |
| **Bianchi** | -100 … +100 | Agisce sul punto più chiaro | -5…-15 se il bianco è bruciato |
| **Neri** | -100 … +100 | Agisce sul punto più scuro | -5…-15 per neri più profondi |
| **Contrasto (curva sigmoide)** | 0,00 … 1,00 | Aumenta la separazione tra luci e ombre | 0,20–0,35 naturale; 0,45+ per effetto deciso |

**Attenzione:** il contrasto predefinito è **0,35**, già presente. Se aumenti anche luci/ombre, il risultato può diventare troppo duro. Guarda sempre la foto alla dimensione finale.

### 4.4 Colore

| Controllo | Intervallo | Cosa fa | Consiglio |
|---|---|---|---|
| **Vivacità selettiva** | 0,00 … 1,00 | Rende più vivi i colori spenti senza esagerare con quelli già saturi | 0,20–0,45 |
| **Saturazione** | 0,00 … 2,00 | Aumenta o riduce tutti i colori | 0,95–1,10; 0 per bianco e nero |
| **Saturazione rossi** | -100 … +100 | Corregge rossi, arancioni e incarnati | -10…+10; attenzione alla pelle |
| **Saturazione verdi** | -100 … +100 | Corregge prati, foglie, vegetazione | +5…+15 per paesaggi |
| **Saturazione blu** | -100 … +100 | Corregge cielo e acqua | +5…+15 per paesaggi; -10 se il cielo è troppo carico |

**Regola per i ritratti:** saturazione sotto 1,00 e vivacità moderata. La pelle non deve diventare arancione o “plastica”.

### 4.5 Dettaglio e nitidezza

| Controllo | Intervallo | Cosa fa | Consiglio |
|---|---|---|---|
| **Chiarezza (micro-contrasto)** | 0,00 … 1,00 | Aumenta il contrasto locale e la sensazione di dettaglio | 0,05–0,20 ritratti; 0,20–0,35 paesaggi |
| **Dehaze (rimozione velo)** | 0,00 … 1,00 | Toglie la foschia e aumenta la trasparenza | 0,05–0,20; oltre 0,30 può scurire troppo |
| **Nitidezza (quantità)** | 0,00 … 5,00 | Quanto forte è la nitidezza | 0,8–1,3 ritratti; 1,2–1,8 paesaggi; 1,5–2,0 stampa |
| **Nitidezza (raggio)** | 0,50 … 4,00 | Spessore del dettaglio | 1,0–1,5 ritratti; 1,2–1,8 paesaggi |
| **Riduzione rumore luminanza** | 0 … 100 | Toglie il rumore chiaro/scuro (grana) | 88 con AUTO; 30–60 solo se vuoi più texture |
| **Riduzione rumore colore** | 0 … 100 | Toglie le macchie colorate | 92 con AUTO; 50–75 per interventi manuali |

**Come funziona la nitidezza:** viene applicata solo alla luminanza, quindi non crea bordi colorati. La maschera ha una **soglia sul rumore**: interviene sui dettagli veri e lascia pulite le zone piatte, così la grana non torna visibile dopo la nitidezza.

**Come funziona la riduzione rumore:** è un **denoise ibrido**. Un guided filter separa base e dettaglio; il dettaglio viene “coringato” per spegnere solo la grana fine. Nelle zone realmente piatte (cieli, pareti, ombre) interviene anche un secondo passaggio **non-local means** che elimina i residui senza toccare visi, capelli e tessuti. La crominanza viene pulita a metà risoluzione: è più veloce e il risultato visivo è lo stesso.

### 4.6 RIMUOVI GRANA (AUTO ISO)

Questo è il pulsante **un clic** per le foto rumorose. È **attivo di default** e si trova subito sotto **PIÙ LUMINOSA**, sia nel tab Batch sia nella finestra AVANZATE.

**Quando lo premi, imposta:**

- riduzione rumore luminanza **88**;
- riduzione rumore colore **92**;
- nitidezza quantità **0,9**;
- nitidezza raggio **0,9**.

La forza della riduzione si adatta automaticamente all'ISO del RAW:

| ISO | Fattore applicato |
|---|---|
| fino a 200 | 0,45 (molto delicato) |
| 201–400 | 0,60 |
| 401–800 | 0,76 |
| 801–1600 | 0,90 |
| 1601–2000 | 0,97 |
| 2001–3200 | 1,08 |
| 3201–6400 | 1,20 |
| oltre 6400 | 1,35 (più forte) |

**Quando usarlo:** ISO 800+, interni, sera, concerti, sport, foto con ombre sollevate. Con il profilo predefinito è già attivo: non devi fare nulla.

**Quando non usarlo:** ISO 100–400 con luce buona, still life puliti, foto in cui vuoi conservare la grana.

**Come annullarlo:** premi di nuovo il pulsante. Il programma ripristina i valori che avevi prima (quantità e raggio di nitidezza compresi). Il pulsante torna viola e la scritta torna **RIMUOVI GRANA (AUTO ISO)**.

> Se preferisci, puoi regolare a mano **Riduzione rumore luminanza** e **Riduzione rumore colore**. Il pulsante è solo una scorciatoia: non blocca i valori manuali.

### 4.7 Curva tonale e split toning

**Curva tonale:**

| Voce | Effetto |
|---|---|
| **Lineare** | Nessuna curva: massimo controllo naturale |
| **Media** | Contrasto leggero |
| **Forte** | Contrasto deciso |
| **Contrasto Alto** | Contrasto molto marcato |
| **Schiarisci** | Immagine più luminosa e aperta |
| **Scurisci** | Immagine più scura e densa |

**Split toning:**

- **Split toning ombre (intensità):** 0–100; colora le zone scure.
- **Colore ombre:** colore in formato esadecimale, per esempio `#2b4c7e` (blu).
- **Split toning luci (intensità):** 0–100; colora le zone chiare.
- **Colore luci:** per esempio `#e0b070` (caldo).

**Consiglio:** split toning a **5–15** è elegante; oltre 30 diventa un effetto stilizzato. Per un look cinema: ombre blu e luci calde, entrambe a 10–15.

### 4.8 Effetti

| Controllo | Intervallo | Cosa fa | Consiglio |
|---|---|---|---|
| **Vignettatura** | -100 … +100 | Negativo scurisce gli angoli; positivo li schiarisce | -10…-25 per concentrare l'attenzione |
| **Grana** | 0 … 100 | Aggiunge grana fotografica | 8–15 per bianco e nero o look pellicola |

La grana viene generata in modo casuale ma **ripetibile**: la stessa foto produce sempre lo stesso risultato.

### 4.9 Ripristina tutti i parametri di sviluppo

Riporta gli slider, la curva e lo split toning ai valori predefiniti. **Non** cancella il watermark, la destinazione, i nomi file o le credenziali cloud. Se il pulsante **RIMUOVI GRANA** era attivo, viene disattivato.

---

## 5. Scheda Wi-Fi FTP

La scheda **Wi-Fi FTP** accende un piccolo server FTP dentro il programma. Serve a far arrivare gli scatti dalla fotocamera al PC **senza software esterni**. È pensata per chi vuole: scatta → la foto arriva → il cliente riceve l'anteprima già pronta.

### 5.1 Accensione e dati di configurazione

1. Apri la scheda **Wi-Fi FTP**.
2. Sposta su **ON** l'interruttore **RICEZIONE WI-FI FTP** (oppure premi **ACCENDI WI-FI FTP**).
3. Il programma mostra i dati da inserire nella fotocamera:

| Voce | Valore |
|---|---|
| **IP** | l'indirizzo locale del PC (cambia da rete a rete) |
| **Porta** | `2121` |
| **Utente** | `camera` |
| **Password** | `1234` |

Il pulsante **COPIA DATI** copia questi valori negli appunti.

> Il PC e la fotocamera devono essere sulla **stessa rete** (stesso router Wi-Fi o cavo). Se la fotocamera crea una propria rete DIRECT, collega il PC a quella rete.
>
> Al primo avvio Windows può chiedere l'autorizzazione del firewall per la porta **2121**: consenti l'accesso sulle **reti private**.

### 5.2 Cosa succede quando arriva uno scatto

1. La fotocamera carica il file nella cartella **Originali** della sessione corrente, ad esempio `Originali\2026-11-02_211604`.
2. Appena il trasferimento è completo, il programma sviluppa il RAW con **WB e matrice colore della fotocamera**.
3. **Fujifilm** usa la demosaicizzazione **AAHD (qualità 12)**, gli altri marchi **AHD (3)**.
4. Il lato lungo viene ridotto a **2000 px** con Lanczos.
5. In basso a sinistra compare **File: nome originale**; in basso a destra il **copyright/watermark**, con testo bianco su bordo nero per restare leggibile su sfondi chiari e scuri. I testi lunghi vengono troncati con puntini di sospensione.
6. Il JPEG qualità **85** viene salvato in **Anteprime_Cliente** della stessa sessione. Se attivo, il copyright viene scritto anche nei metadati **EXIF/IPTC**. L'originale resta intatto.
7. La **galleria cliente** della sessione viene aggiornata con la nuova anteprima.

I pulsanti **CARTELLA ORIGINALI**, **CARTELLA ANTEPRIME** e **APRI GALLERIA** aprono le cartelle della sessione corrente.

> Ogni accensione del server crea una **sessione datata** (`AAAA-MM-GG_HHMMSS`). In questo modo gli scatti di servizi diversi non si mescolano e puoi consegnare al cliente solo la galleria che gli appartiene.

### 5.3 Copyright nei metadati EXIF/IPTC

L'interruttore **Aggiungi copyright/watermark** è attivo di default. Il testo si imposta in **AVANZATE → WATERMARK → Testo watermark**. Se il campo è vuoto viene usato `© Franchetti <anno>`. Il nome del file originale viene scritto sempre.

L'interruttore **Scrivi copyright nei metadati EXIF/IPTC** aggiunge il copyright dentro il file, non solo sopra l'immagine:

| Blocco | Campi |
|---|---|
| **EXIF** | `Artist`, `Copyright`, `ImageDescription` |
| **IPTC** | `By-line`, `Copyright Notice`, `Caption-Abstract`, `Object Name` |

L'autore si imposta in **AVANZATE**. Vale sia per il batch sia per le anteprime FTP. L'IPTC viene scritto direttamente nel blocco APP13/Photoshop 3.0, senza installare altri programmi.

### 5.4 Galleria cliente

Per ogni sessione il programma prepara una galleria pronta da consegnare:

`Immagini\FranchettiRawConverterPro\Tethering\Galleria_Cliente\<sessione>\index.html`

La galleria:

- mostra le miniature delle anteprime;
- ha una **casella di selezione** per ogni foto;
- permette **Seleziona tutte**, **Deseleziona**, **Copia selezione** e **Scarica elenco .txt**;
- mostra quante foto sono state selezionate;
- funziona **senza server e senza internet**: puoi copiarla su una chiavetta, condividerla in rete o allegarla a una email.

Il cliente apre `index.html`, guarda le foto, spunta quelle che preferisce e ti invia l'elenco dei nomi.

> La galleria si rigenera a ogni nuova anteprima. Se il cliente ha già aperto la pagina, ricaricala per vedere gli ultimi scatti.

### 5.5 Invio automatico ai cloud

Nel tab **Wi-Fi FTP** trovi l'interruttore per inviare automaticamente le anteprime ai canali cloud già attivi (**Telegram** e **Dropbox**). È **spento per default**: nessun file esce dal computer senza che tu lo abbia deciso. Attivalo solo se vuoi una copia di sicurezza o una notifica immediata.

### 5.6 Spegnimento

Sposta l'interruttore su **OFF** (o premi **SPEGNI WI-FI FTP**). Il server viene chiuso in modo sicuro e la porta **2121** torna libera.

### 5.7 Quali fotocamere funzionano davvero

- **Funzionano direttamente** i modelli con un client **FTP integrato** nel menu di rete: molti Nikon, Canon, Fujifilm e alcuni Sony.
- **Non funzionano da soli** i modelli che non hanno FTP nella fotocamera. In quel caso usa l'app del produttore (EOS Utility, NX Tether, X Acquire, Imaging Edge, Lumix Tether…), la scheda di memoria o la cartella monitorata nella scheda **Tethering & Cloud**.
- **Bluetooth:** non esiste un trasferimento RAW universale e veloce via Bluetooth. Il programma non simula questa funzione.

---

## 6. Scheda Tethering & Cloud

### 6.1 Tutte le marche: Canon, Nikon, Fujifilm, Panasonic, OM System, Leica

Il programma **non pilota direttamente** il corpo macchina di queste marche. Usa il software di tethering del produttore, che salva gli scatti in una cartella: il programma monitora quella cartella e applica automaticamente la pipeline completa.

1. Apri il software di tethering della tua fotocamera:
   - **Canon:** EOS Utility / Canon tethering;
   - **Nikon:** NX Tether (o SnapBridge, se il modello lo prevede);
   - **Fujifilm:** X Acquire / tethering Fujifilm;
   - **Panasonic:** Lumix Tether;
   - **OM System / Olympus:** OM Capture;
   - **Leica:** Leica Tethered / Image Shuttle.
2. Imposta nel software la **cartella di destinazione** degli scatti (per esempio `Immagini\Tethering`).
3. Nel programma apri **Tethering & Cloud**, scegli quella cartella come **Cartella fotocamera** e una cartella output diversa.
4. Premi **AVVIA MONITORAGGIO CARTELLA**.
5. Scatta: appena il file è completo, il programma lo sviluppa con le impostazioni correnti e lo salva nella cartella output.

> Per Canon, Nikon, Fujifilm, Panasonic, OM System e Leica il flusso è quindi **software del produttore + hot-folder**. Non serve installare driver proprietari nel programma.

### 6.2 Sony Wi-Fi — Smart Remote Control

Il programma può comandare una Sony A7S (o modello compatibile) via Wi-Fi. La fotocamera **non invia da sola** le foto: è il programma a comandarla.

**Preparazione:**

1. Sulla fotocamera apri l'app **Smart Remote Control** (PlayMemories Camera Apps).
2. Collega il PC alla rete Wi-Fi creata dalla fotocamera: il nome è simile a `DIRECT-xxxx:ILCE-7S`.
3. Attendi che il PC abbia un indirizzo di rete (di solito `192.168.122.x`).
4. Nel programma premi **CONNETTI FOTOCAMERA**.
5. Premi **SCATTA E SCARICA** per scattare e trasferire la foto.
6. **DIAGNOSI** mostra informazioni utili se la connessione non funziona.

**Consigli:**

- Disattiva temporaneamente il firewall di Windows solo per la rete della fotocamera, se la connessione viene bloccata.
- Non usare contemporaneamente VPN o reti aziendali restrittive.
- Se la fotocamera si spegne, riconnetti la rete Wi-Fi e premi di nuovo **CONNETTI FOTOCAMERA**.
- La distanza ideale è di pochi metri, senza muri spessi.

### 6.3 Hot-folder (cartella monitorata)

È il modo più semplice per automatizzare l'arrivo delle foto.

1. **Cartella fotocamera:** la cartella da controllare (per esempio una cartella sincronizzata da Dropbox, Google Drive, Imaging Edge o una cartella di rete).
2. **Cartella output:** dove salvare le foto sviluppate.
3. Premi **AVVIA MONITORAGGIO CARTELLA**. Il pulsante diventa **DISATTIVA MONITORAGGIO**.

Quando arriva un file supportato, il programma aspetta che la scrittura sia finita (dimensione stabile), poi lo converte con le impostazioni correnti della scheda Batch. Ignora la cartella di output e i file già prodotti, quindi non entra in un ciclo infinito.

**Consiglio:** usa una cartella di appoggio dedicata solo all'arrivo delle foto. Non puntare il monitoraggio sulla cartella che contiene l'intero archivio: sarebbe inutile e lento.

### 6.4 Credenziali Cloud

**Telegram (operativo):**

- **Telegram Bot Token:** lo ottieni da `@BotFather` su Telegram.
- **Telegram Chat ID:** l'ID della chat o del canale che deve ricevere le foto.
- Attiva la casella **Telegram**.
- Il programma invia una foto alla volta al termine dell'elaborazione. Non invia cartelle né file non immagine.

**Dropbox (operativo):**

- **Dropbox Access Token:** crea un token con i permessi di scrittura nel tuo account Dropbox.
- Attiva la casella **Dropbox**.
- Il file viene caricato nella radice dell'account (o nella cartella consentita dal token), con rinomina automatica se esiste già un file con lo stesso nome.

**Canali non attivi:**

- **Google Drive (non attivo)**
- **Meta FB/IG (non attivo)**
- **SwissTransfer (non attivo)**

Questi campi sono predisposti, ma l'invio viene saltato senza errori. Non perdere tempo a configurarli in questa versione.

**Privacy:** i token sono credenziali sensibili. Non condividerli, non metterli in screenshot e non salvarli in un file di configurazione che poi condividi.

---

## 7. Scheda Log: messaggi ed errori

La scheda **Log** mostra in tempo reale:

- file avviati, completati, saltati o falliti;
- algoritmo di demosaic usato (AHD per Bayer, AAHD 12 per Fujifilm X-Trans);
- numero di processi attivati;
- messaggi di tethering, cloud ed eventuali errori.

- **Svuota log:** cancella il contenuto visualizzato.
- **Salva log su file:** salva un file di testo utile per assistenza o per capire un errore.

**Consiglio:** se un file non viene convertito, salva il log e controlla la riga con **Errore**. Spesso il problema è un file corrotto, un percorso non accessibile o un formato non supportato.

---

## 8. Impostazioni consigliate per tipo di foto

### 7.1 Tabella rapida

| Tipo di foto | Lato max | Qualità | Formato | PIÙ LUMINOSA | Rimuovi grana | Nitidezza | Watermark |
|---|---|---:|---:|---|---|---|---|---|
| Web / social | 2048 | 90 | JPEG | Solo se scura | AUTO | 0,8 / 0,8 | Sì, piccolo |
| Social alta qualità | 3000 | 90 | JPEG | Solo se scura | AUTO | 0,9 / 0,9 | Sì |
| Stampa fine art | Originale | 100 | TIFF | No | AUTO | 0,7 / 1,0 | No |
| Archivio | Originale | 95 | JPEG | No | AUTO | 0,6 / 1,0 | No |
| Ritratto | 3000 | 92 | JPEG | Solo se scuro | AUTO | 0,8 / 0,9 | Solo se richiesto |
| Paesaggio | 3000 | 92 | JPEG | Solo se scuro | AUTO | 1,0 / 1,0 | No |
| Notte / concerto | 3000 | 92 | JPEG | No | AUTO | 0,9 / 0,9 | No |
| Bianco e nero | 3000 | 92 | JPEG | No | AUTO | 0,9 / 0,9 | Facoltativo |
| Prova rapida | 1200 | 88 | JPEG | No | AUTO | 0,8 / 0,8 | No |

> “AUTO” significa **RIMUOVI GRANA (AUTO ISO)** attivo: la forza viene calibrata sull'ISO del RAW. È il profilo predefinito, non un'eccezione.

### 7.2 Consigli per ISO

| ISO | Riduzione rumore | Note |
|---|---|---|
| 100–400 | AUTO (0,45–0,60) | Lascia il dettaglio naturale, grana quasi assente |
| 400–800 | AUTO (0,76) | Solo se vedi rumore nelle ombre |
| 800–1600 | AUTO (0,90) | Il pulsante è già calibrato |
| 1600–2000 | AUTO (0,97) | Pulito senza effetto plastica |
| 2001–3200 | AUTO (1,08) | Controlla la pelle nei ritratti |
| 3201–6400 | AUTO (1,20) | AUTO; controlla la pelle |
| Oltre 6400 | AUTO (1,35) | AUTO; valuta un formato più piccolo |

**Regola:** meglio un po' di grana che una pelle “liscia come plastica”. Se il risultato è troppo morbido, abbassa la riduzione luminanza di 10–15 punti. Il denoise ibrido lavora soprattutto nelle zone piatte, quindi conserva meglio i dettagli rispetto a un filtro unico.

### 7.3 Consigli per ritratti

- **Esposizione:** +0,2…+0,4 se la pelle è scura.
- **Luci:** -10…-15 per non bruciare il viso.
- **Ombre:** +10…+20 per aprire gli occhi.
- **Contrasto:** 0,20–0,30.
- **Vivacità:** 0,15–0,25.
- **Saturazione:** 0,95–1,00.
- **Chiarezza:** 0,05–0,10.
- **Nitidezza:** 0,8–1,0, raggio 0,9.
- **Riduzione rumore:** AUTO; il preset **Ritratto** è un buon punto di partenza.

### 7.4 Consigli per paesaggi

- **Contrasto:** 0,30–0,45.
- **Vivacità:** 0,30–0,45.
- **Chiarezza:** 0,20–0,30.
- **Dehaze:** 0,10–0,20.
- **Verdi:** +5…+12.
- **Blu:** +3…+8, ma non esagerare con il cielo.
- **Nitidezza:** 0,9–1,2, raggio 1,0.

### 7.5 Consigli per notte e concerti

- Non alzare troppo l'esposizione: il rumore aumenta. Se usi **PIÙ LUMINOSA**, controlla il risultato al 100%: il limite automatico evita eccessi, ma un notturno resta un notturno.
- Lascia attivo **RIMUOVI GRANA (AUTO ISO)**.
- Riduci il contrasto a 0,20–0,30 per non perdere dettaglio nelle ombre.
- Nitidezza 0,9–1,0, raggio 0,9.
- Se i colori sono troppo sporchi, alza la riduzione rumore colore a 95.
- Converti a 3000 px: il rumore è meno visibile, i dettagli restano e il file è più gestibile.

---

## 9. Flussi di lavoro pronti all'uso

### 8.1 Web e social in 4 passi

1. Seleziona la cartella RAW.
2. Scegli **2048** px, **JPEG**, qualità **90**.
3. Attiva **PIÙ LUMINOSA** solo se le foto sono scure.
4. Avvia. **RIMUOVI GRANA (AUTO ISO)** è già attivo: non serve altro per ISO alti.

### 8.2 Consegna al cliente

1. **3000** px, **JPEG**, qualità **95** (o preset **Ritratto**).
2. **PIÙ LUMINOSA** attiva solo sulle foto sottoesposte.
3. **RIMUOVI GRANA (AUTO ISO)** già attivo.
4. Watermark solo se previsto dal contratto.
5. Controlla 5 foto campione prima di consegnare tutto.

### 8.3 Stampa fine art

1. **Originale**, **TIFF**, qualità **100** (preset **Stampa Fine Art**).
2. **PIÙ LUMINOSA** spenta.
3. Nitidezza **0,7**, raggio **1,0**.
4. **RIMUOVI GRANA (AUTO ISO)** attivo: a risoluzione piena il denoise non-locale richiede più tempo, ma il file resta pulito.
5. Nessun watermark.
6. Verifica la stampa con il laboratorio: il TIFF è senza perdita.

### 8.4 Archivio

1. **Originale**, **JPEG**, qualità **95** (preset **Archivio JPEG**).
2. EXIF attivo.
3. Nessun watermark.
4. **RIMUOVI GRANA (AUTO ISO)** attivo, salvo RAW già puliti a ISO basso.
5. Conserva anche i RAW originali su un disco separato.

### 8.5 Bianco e nero

1. Preset **Bianco e Nero**.
2. Saturazione **0**.
3. Contrasto **0,40–0,50**.
4. Chiarezza **0,20–0,30**.
5. Grana **8–15**.
6. Nitidezza **1,3–1,6**.

### 8.6 Tethering in studio

1. Per Canon, Nikon, Fujifilm, Panasonic, OM System o Leica apri il software di tethering della marca e imposta la sua cartella di destinazione. Per Sony puoi usare il Wi-Fi diretto.
2. Apri **Tethering & Cloud**.
3. Scegli la cartella di arrivo (o la cartella del software del produttore) e la cartella output.
4. Avvia il monitoraggio.
5. Scatta: il programma converte automaticamente.
6. Se necessario, attiva **Telegram** o **Dropbox** per l'invio immediato.

---

## 10. Domande frequenti e soluzione problemi

### Il programma è lento. Perché?

- La prima conversione è più lenta: il programma carica le librerie.
- Il profilo predefinito **3000 px + denoise ibrido** richiede più tempo di un 1920 px senza denoise: su 4 RAW da 24 MP servono circa 13 secondi in parallelo.
- **Originale** e **Stampa Fine Art** richiedono più tempo e RAM: il denoise non-locale lavora anche a 24 MP (circa 40-45 secondi per foto).
- Con RAW da 50–60 MP il numero di processi viene ridotto per non esaurire la memoria.
- Chiudi browser, giochi e altri programmi pesanti.
- Per il web leggerissimo usa **2048 px** o disattiva **RIMUOVI GRANA**: è molto più veloce e spesso sufficiente.
- Non convertire due volte la stessa cartella nella stessa destinazione.

### Un file dà errore. Cosa faccio?

1. Apri il **Log** e cerca la riga con **Errore**.
2. Verifica che il file si apra con un altro programma.
3. Prova a convertirlo da solo.
4. Se è corrotto, escludilo: il batch continuerà con gli altri.
5. Salva il log e segnala il problema con il nome del file e il messaggio.

### Perché alcuni file vengono saltati?

La politica **Se esiste** è impostata su **Salta** oppure il file non è un formato supportato. Controlla anche che la cartella di output non sia la stessa della sorgente.

### Perché il watermark è troppo grande o troppo piccolo?

La dimensione è in **pixel**. Per una foto 1920 px usa 14–18; per 3000 px usa 24–32; per 6000 px usa 40–60. Il logo viene ridimensionato al 15% del lato lungo.

### La foto è troppo chiara o troppo scura.

- Se **PIÙ LUMINOSA** è attiva, disattivala e regola manualmente **Esposizione**.
- Controlla **Luci** e **Ombre**.
- Premi **Ripristina tutti i parametri di sviluppo** e riparti.
- Se la foto è bruciata o nera, non c'è recupero: il RAW non contiene più informazione.

### La pelle è diventata “di plastica”.

Hai usato troppa riduzione rumore o troppa nitidezza. Abbassa **Riduzione rumore luminanza** di 10–20 punti e **Nitidezza** a 0,8–1,0. Per i ritratti meglio un po' di grana naturale.

### Il cielo è troppo saturo.

Abbassa **Saturazione blu** e **Vivacità**. Se il cielo è bruciato, usa **Luci** negativo e **Bianchi** negativo.

### La Sony non si connette.

- La fotocamera deve essere in **Smart Remote Control**.
- Il PC deve essere collegato alla rete Wi-Fi `DIRECT-xxxx:ILCE-7S`.
- L'indirizzo del PC deve essere `192.168.122.x`.
- Prova **DIAGNOSI**.
- Disattiva VPN e firewall per quella rete.
- Riavvia la fotocamera e riconnetti.

### Uso Canon, Nikon, Fujifilm, Panasonic, OM System o Leica: posso collegarle direttamente?

Il programma non controlla direttamente questi corpi macchina. Apri il software di tethering del produttore (EOS Utility, NX Tether, X Acquire, Lumix Tether, OM Capture, Leica Tethered), fai salvare gli scatti in una cartella e monitora quella cartella in **Tethering & Cloud**. Il risultato finale è lo stesso: ogni scatto viene sviluppato automaticamente.

### Telegram non invia.

- Controlla **Bot Token** e **Chat ID**.
- Apri il bot su Telegram e premi **Start** almeno una volta.
- La casella **Telegram** deve essere attiva.
- Verifica la connessione Internet e che il token non sia scaduto.

### Dropbox non carica.

- Il token deve avere i permessi di scrittura.
- La casella **Dropbox** deve essere attiva.
- Token scaduti o revocati vanno rigenerati.

### Posso usare il programma su Mac?

No: è un'applicazione Windows 10/11.

### Il programma invia i miei dati?

No. Non c'è telemetria. L'unica connessione è quella che attivi tu: Sony Wi-Fi, Telegram o Dropbox. I token restano sul tuo computer.

### Dove sono i file convertiti?

Nella **Cartella output** scelta. Il percorso è mostrato anche nella barra di stato in basso. Il pulsante **Apri cartella output** la apre subito.

### Posso annullare un batch lungo?

Sì. Premi **ANNULLA**. I file già completati restano; quelli in corso vengono interrotti e i file parziali vengono rimossi.

### Perché il file JPEG è più pesante del solito?

Qualità 95–100 e subsampling 4:4:4 producono file grandi. Per il web usa qualità **90** e **2048 px**; per la stampa è normale che il file sia grande. Con il profilo predefinito 3000 px / qualità 90 i JPEG restano in genere tra 0,6 e 1,3 MB.

---

## 11. Glossario semplice

| Termine | Significato |
|---|---|
| **RAW** | File grezzo della fotocamera: contiene molti più dati di un JPEG e permette correzioni migliori. |
| **JPEG** | Formato compresso, leggero e universale. Ottimo per web e condivisione. |
| **PNG** | Formato senza perdita, con supporto trasparenza. Utile per grafica, non per foto normali. |
| **TIFF** | Formato senza perdita, pesante, usato per stampa e archiviazione. |
| **WebP** | Formato moderno, leggero, per siti web. |
| **sRGB** | Spazio colore standard, compatibile con la maggior parte di schermi e servizi. |
| **EXIF** | Dati di scatto salvati nel file: data, fotocamera, ISO, tempi, GPS. |
| **ISO** | Sensibilità della fotocamera. ISO alto = più rumore. |
| **EV** | Unità di esposizione: +1 EV raddoppia la luce, -1 EV la dimezza. |
| **Bilanciamento del bianco** | Corregge la dominante di colore della luce. |
| **Luminanza** | Informazione di chiaro/scuro, separata dal colore. |
| **Crominanza** | Informazione di colore, separata dalla luminanza. |
| **Guided filter** | Filtro intelligente che separa base e dettaglio: spegne la grana fine e protegge i bordi. |
| **Non-local means** | Secondo passaggio di denoise che confronta zone simili dell'immagine; viene applicato solo alle aree piatte. |
| **Demosaic** | Ricostruzione del colore dai dati del sensore RAW. |
| **AHD / AAHD** | Algoritmi di demosaic: AHD (qualità 3) per i sensori Bayer, AAHD (qualità 12) per Fujifilm X-Trans. |
| **Lanczos** | Metodo di ridimensionamento di alta qualità. |
| **Vignettatura** | Scurimento o schiarimento degli angoli. |
| **Split toning** | Colorazione separata di ombre e luci. |
| **Watermark** | Firma o logo sovrapposto alla foto. |
| **Hot-folder** | Cartella controllata automaticamente: quando arriva un file, viene convertito. |
| **Tethering** | Controllo della fotocamera dal computer. |

---

## 12. Scheda riassuntiva da stampare

### Web / social

- Lato max: **2048**
- Qualità: **90**
- Formato: **JPEG**
- PIÙ LUMINOSA: **solo se scura**
- Rimuovi grana: **AUTO**
- Nitidezza: **0,8 / 0,8**
- Watermark: **sì, 14–18 px**

### Consegna cliente

- Lato max: **3000**
- Qualità: **95**
- Formato: **JPEG**
- PIÙ LUMINOSA: **solo se scura**
- Rimuovi grana: **AUTO**
- Nitidezza: **0,8 / 0,9**
- Watermark: **secondo accordo**

### Stampa fine art

- Lato max: **Originale**
- Qualità: **100**
- Formato: **TIFF**
- PIÙ LUMINOSA: **no**
- Rimuovi grana: **AUTO**
- Nitidezza: **0,7 / 1,0**
- Watermark: **no**

### Archivio

- Lato max: **Originale**
- Qualità: **95**
- Formato: **JPEG**
- PIÙ LUMINOSA: **no**
- Rimuovi grana: **AUTO**
- Nitidezza: **0,6 / 1,0**
- EXIF: **sì**
- Watermark: **no**

### Notte / ISO alto

- Lato max: **3000**
- Qualità: **92**
- Formato: **JPEG**
- PIÙ LUMINOSA: **no**
- Rimuovi grana: **AUTO**
- Nitidezza: **0,9 / 0,9**
- Watermark: **no**

---

**Franchetti Raw Converter Pro v2.59.0** - Guida completa.  
**1 Dicembre 2026**
Per assistenza, salva il **Log** e descrivi il passaggio che ha causato il problema.
