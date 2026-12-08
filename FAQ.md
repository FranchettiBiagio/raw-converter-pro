# Domande Frequenti (FAQ)

**Franchetti Raw Converter Pro v2.59.0**

---

## 📋 Generali

### D: È davvero gratuito? Anche per uso commerciale?
**R:** Sì. Licenza **MIT** — uso libero personale e commerciale. Attribuzione apprezzata ma non obbligatoria oltre la licenza.

### D: Devo installarlo?
**R:** No. È **portatile** — singolo `.exe` (~92 MB). Doppio clic e funziona. Nessun installer, nessun registro, nessuna cartella AppData.

### D: Funziona su Mac / Linux?
**R:** Su Windows c'è il pacchetto pronto. Su Linux e macOS lo stesso programma
si avvia dal sorgente, in versione **sperimentale**: servono Python 3.11/3.12 e
Tk, poi `pip install -r requirements.txt` e `python3 main.py`. Istruzioni:
[LINUX_MACOS.md](LINUX_MACOS.md). Non ci sono pacchetti `.deb`, `.AppImage` o
`.dmg`, e macOS non è ancora stato provato su una macchina reale.

### D: Perché ~92 MB per un "semplice convertitore"?
**R:** Include **runtime Python 3.12 completo** + **LibRaw** (decodifica RAW C++) + **scikit-image** (Y/Cb/Cr e guided filter) + **Pillow** (imaging) + **NumPy** + **customtkinter** + **watchdog** + **piexif** + **requests** + **pyftpdlib** (server FTP) + **OpenCV headless** (resize Lanczos e overlay delle anteprime). Zero dipendenze esterne = funziona ovunque.

### D: I miei file RAW originali vengono modificati?
**R:** **Mai.** L'app li apre in **sola lettura**. Scrive solo i nuovi JPEG nella cartella di destinazione scelta.

---

## 🔧 Tecnici

### D: Quali formati RAW supporta esattamente?
**R:** 25+ formati via **rawpy/LibRaw 0.21+** con **AHD** (qualità 3) per i sensori Bayer e **AAHD** (qualità 12) per Fujifilm X-Trans; WB e matrice colore vengono lette dalla fotocamera:
- Sony: ARW, SRF, SR2
- Canon: CR2, CR3, CRW
- Nikon: NEF, NRW
- Fujifilm: RAF
- Olympus/OM System: ORF
- Panasonic: RW2, RAW
- Adobe/Universale: DNG
- Pentax: PEF, Samsung: SRW, Sigma: X3F, Hasselblad: 3FR, Imacon: FFF, Leica: RWL, Kodak: DCR/K25/KDC, Leaf: MOS, Minolta: MRW

### D: Perché i miei NEF HE / HE\* non si aprono?
**R:** Perché non tutti i `.nef` sono lo stesso formato. Nikon scrive i NEF in tre modi: non compresso, compresso senza perdita e **HE / HE\*** (*High Efficiency*, compressione lossy proprietaria usata da Z6 III, Z8, Z9, Z50 II, Z5 II e altre).

I file HE e HE\* non sono decodificati da **nessuna release stabile di LibRaw**, la libreria che il programma usa tramite `rawpy`. Il supporto esiste solo nello snapshot di sviluppo LibRaw 202611, limitato a quattro corpi (Z6 III, Z8, Z9, Zf), e `rawpy` compila le proprie release stabili solo contro release stabili di LibRaw: quindi non è attivabile senza consegnare un binario compilato a mano.

Nel frattempo: converti i file HE / HE\* in NEF standard con **Nikon NX Studio**, oppure imposta la fotocamera su NEF standard o lossless compresso. Tutti gli altri NEF si aprono normalmente.

### D: Come vengono calibrati i colori delle diverse fotocamere?
**R:** rawpy/LibRaw legge **bilanciamento del bianco** e **matrice colore** dalla fotocamera e converte in sRGB. Con Fujifilm viene usato **AAHD 12**; con gli altri marchi **AHD 3**. Se la versione di rawpy non espone il flag `use_camera_matrix`, LibRaw applica comunque il profilo camera predefinito quando il WB camera è attivo.

### D: Preserva i metadati EXIF (GPS, impostazioni, orientamento)?
**R:** **Sì, dalla v2.50.1.** Estrazione binaria EXIF completa con correzione orientamento (`Orientation=1`). Funziona anche sui RAW (ARW testato). Dalla **v2.58.0** puoi scrivere anche il copyright nei metadati: EXIF `Artist`, `Copyright`, `ImageDescription` e IPTC `By-line`, `Copyright Notice`, `Caption-Abstract`, `Object Name`.

### D: Posso scegliere la posizione del watermark?
**R:** **Sì, dalla v2.51.** Cinque posizioni: basso/alto a destra o sinistra, centro. Margine proporzionale e ombra per leggibilità.

### D: C'è una versione a riga di comando (CLI)?
**R:** La GUI è il metodo principale. Dalla v2.53 sono disponibili due modalità diagnostiche: `--converti-test <sorgente> <uscita>` e `--batch-test <sorgente> <cartella>`.

### D: Supporta profili colore (Adobe RGB, ProPhoto)?
**R:** **No: l'output è sempre sRGB con profilo ICC incorporato.** Le opzioni Adobe RGB/ProPhoto non erano realmente implementate e sono state rimosse per evitare risultati errati.

### D: Quanto è veloce?
**R:** Dipende dalla CPU e dal profilo scelto. Con **Bilanciato** e il profilo predefinito **3000 px + denoise** 4 RAW Sony A7S da 24 MP richiedono circa **12,8 s** in batch e **8–9 s** per una singola foto. **Veloce** usa tutti i core logici e un denoise più leggero; **Massima qualità** cura di più denoise e nitidezza. I preset a risoluzione originale (Stampa Fine Art / Archivio) richiedono circa **40-45 s per foto**, perché il denoise non-locale lavora anche a 24 MP. Per il web leggerissimo usa 2048 px o disattiva il denoise.

### D: Come scelgo quanti core usare?
**R:** Apri **PRESTAZIONI** sotto **USA TUTTI I CORE**. Il programma legge core fisici, core logici e RAM libera, poi propone un numero di processi automatico. Puoi cambiare profilo (**Veloce**, **Bilanciato**, **Massima qualità**) o forzare il numero con lo slider. Il pool multi-processo parte solo quando il batch è abbastanza pesante: pochi JPEG leggeri restano sequenziali, che è più veloce.

### D: A cosa serve il benchmark?
**R:** **BENCHMARK SUI MIEI FILE** elabora 1–2 file reali in una cartella temporanea e misura il tempo vero, senza toccare gli originali. Da lì ottieni la stima del batch e, durante la conversione, **file/min** ed **ETA**.

### D: Quanta RAM usa?
**R:** Picco ~1–1,5 GB per processo (RAW 24 MP) e qualcosa in più con il denoise non-locale. Il numero di processi viene ridotto automaticamente se la RAM libera non basta.

### D: Cos'è la pipeline Y/Cb/Cr?
**R:** Elaborazione in spazio **Y/Cb/Cr** (separazione Luminanza/Crominanza):
- Contrasto sigmoidale (curva logistica a "S")
- Vivacità selettiva (solo toni spenti)
- **Denoise ibrido**: guided filter + non-local means solo nelle zone piatte
- **Nitidezza controllata** su solo canale Y, con soglia sul rumore (zero aloni colorati e niente grana amplificata)
- Output con profilo ICC sRGB embedded

---

## 🎨 Watermark

### D: Il watermark si vede su foto chiare?
**R:** Sì. **Testo bianco 80% opacità + ombra nera 1px 50% opacità**. Leggibile su qualsiasi sfondo.

### D: Posso usare caratteri speciali/emoji?
**R:** Sì, **Unicode completo**. Es: `© Franchetti 2026`, `📸 Mario Rossi`, `@handle | sito.com`, `日本語 OK`.

### D: Quale font usa?
**R:** Prova `Arial Bold` → `Arial` → `DejaVuSans` → font bitmap di sistema. Dimensione 8–600.

### D: Posso regolare l'opacità?
**R:** Sì per il logo (slider 0–100%). Il testo usa un'opacità fissa dell'85% con ombra nera per restare leggibile su ogni sfondo.

### D: Posso usare un logo invece del testo?
**R:** **Sì.** Carica PNG trasparente → scaling proporzionale (15% lato lungo) → alpha compositing. Un logo illeggibile viene ignorato senza bloccare la conversione.

---

## 📁 File e Output

### D: Se il file JPG esiste già, cosa succede?
**R:** Dipende dalla politica scelta: **Rinomina** (default) aggiunge `_1`, `_2`…; **Salta** non converte; **Sovrascrivi** sostituisce il file. Due foto dello stesso batch non scrivono mai sullo stesso file.

### D: Posso mantenere la struttura delle cartelle?
**R:** L'output è **flat** nella cartella scelta; le foto con lo stesso nome vengono rinominate automaticamente per non sovrascriversi.

### D: Quale qualità JPEG consigliate?
**R:** **90** (default) = equilibrio ottimale. 75–80 per web/social, 90–95 per stampa/portfolio, 100 non consigliato (file molto più grandi senza guadagno visivo).

### D: Posso convertire in PNG/WebP invece di JPEG?
**R:** **Sì.** Formati disponibili: JPEG, PNG, TIFF e WEBP. Tutti con profilo ICC sRGB incorporato.

### D: Come funziona il tethering?
**R:** Due modalità:
- **Multi-marca / Hot-Folder**: Canon, Nikon, Fujifilm, Panasonic, OM System, Leica e altre marche usano il software di tethering del produttore (EOS Utility, NX Tether, X Acquire, Lumix Tether, OM Capture, Leica Tethered). Il programma monitora la cartella di destinazione e converte ogni scatto appena è completo.
- **Sony A7S**: connessione Wi-Fi DIRECT, scatto remoto e download diretti.

Per tutte le marche la pipeline applicata è la stessa.

### D: Quali servizi cloud supporta?
**R:** **Telegram** (Bot API `sendPhoto`) e **Dropbox** (`files/upload`) sono operativi. Google Drive, Meta e SwissTransfer sono predisposti ma non attivi in questa versione: vengono saltati senza errori. Dalla **v2.58.0** puoi inviare automaticamente le anteprime FTP ai canali attivi con un interruttore nel tab **Wi-Fi FTP**, spento per default.

### D: Come funziona la galleria cliente?
**R:** Ogni sessione FTP crea `Galleria_Cliente\<sessione>\index.html`: una pagina autonoma con miniature, caselle di selezione, **Copia selezione** e **Scarica elenco .txt**. Funziona da cartella condivisa, chiavetta o email, senza server e senza internet. La galleria si rigenera a ogni anteprima.

### D: Dove finiscono gli scatti ricevuti via FTP?
**R:** In una cartella per sessione (`AAAA-MM-GG_HHMMSS`) sotto `Originali`; le anteprime vanno in `Anteprime_Cliente\<sessione>` e la galleria in `Galleria_Cliente\<sessione>`. Sessioni diverse non si mescolano.

---

## 🔒 Privacy & Sicurezza

### D: L'app si connette a Internet?
**R:** **Solo se attivi Cloud Dispatch** (opzionale, esplicito). Altrimenti 100% offline.

### D: Vengono raccolti dati?
**R:** **Zero.** Nessuna telemetria, analytics, crash reporting, registrazione, aggiornamenti auto. File originali mai modificati.

### D: È firmato digitalmente?
**R:** **No** (costo certificato EV ~$300-600/anno). Verifica SHA-256 su GitHub Releases. Firma EV prevista per produzione enterprise.

### D: Windows SmartScreen blocca l'avvio?
**R:** Normale per eseguibili non firmati EV. "Ulteriori informazioni" → "Esegui comunque". Hash SHA-256 verificabile su GitHub Releases.

---

## 🛠️ Build & Sviluppo

### D: Come compilo da sorgente?
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install pyinstaller
python build_exe.py
```

### D: Requisiti build?
- Python 3.12+
- Windows 10/11 x64 (per build .exe nativo)
- Dipendenze in `requirements.txt`

### D: Come aggiungere un formato RAW?
I formati dipendono da **LibRaw** (upstream). Aggiorna `rawpy`/`LibRaw` alla versione più recente.

---

## 📞 Supporto v2.58.0

| Canale | Scopo |
|--------|-------|
| **GitHub Issues** | Bug reports, crash, feature request |
| **GitHub Discussions** | Domande, workflow, tips |
| **Email** | `support@franchetti.dev` (security, licensing) |

---

*FAQ v2.58.0 - 2 Novembre 2026 - Aggiornata ad ogni release*