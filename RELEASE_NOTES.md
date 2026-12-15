# Release Notes v2.59.0

**Franchetti Raw Converter Pro** - Release v2.59.0
**Data**: 1 Dicembre 2026
**Build**: 2.59.0.0

---

## Interfaccia inglese, stesso motore di conversione

La 2.59.0 non cambia il modo in cui le foto vengono sviluppate. Aggiunge una
cosa che mancava e che rende il programma utilizzabile da chi non legge
l'italiano: **tutta l'interfaccia è disponibile in inglese**, comprese le
finestre avanzate, i messaggi di errore, il Wi-Fi FTP, il tethering, le
prestazioni e l'analisi batch.

L'italiano resta completo ed è la lingua predefinita su un Windows italiano.
La verifica automatica confronta i **pixel** di due conversioni dello stesso
RAW con un hash di riferimento: se il motore cambiasse anche di un solo
pixel, il test fallirebbe.

---

## Come viene scelta la lingua

Al primo avvio il programma guarda la lingua dell'interfaccia di Windows:

| Windows | Programma |
|---|---|
| Italiano | Italiano |
| Qualsiasi altra lingua | Inglese |

La scelta si cambia in **Avanzate → Lingua / Language**. Il cambio si applica
al riavvio, così l'interfaccia non si ricostruisce a metà lavoro.

La preferenza è salvata in:

| Sistema | Percorso |
|---|---|
| Windows | `%APPDATA%\FranchettiRawConverterPro\impostazioni.json` |
| Linux | `~/.local/share/FranchettiRawConverterPro/impostazioni.json` |
| macOS | `~/Library/Application Support/FranchettiRawConverterPro/impostazioni.json` |

È l'unico dato scritto fuori dalla cartella del programma. Non contiene
percorsi, nomi di file, credenziali o cronologia: solo la lingua.

---

## Cosa è tradotto

- Finestra principale: sorgente, destinazione, dimensioni, formato, anteprima,
  correzioni rapide, stato e barra di avanzamento.
- Regolazioni avanzate: tutte le sezioni, le etichette degli slider, curva
  tonale, split toning, LUT, nomi file, watermark, preset e configurazione.
- Wi-Fi FTP, tethering multi-marca, Sony Wi-Fi diretto, credenziali cloud.
- Prestazioni adattive, benchmark, analisi Smart Batch e messaggi di stato.
- Dialoghi di errore e di conferma, voci dei menu a tendina e nomi dei preset
  integrati. I valori salvati nei file restano quelli interni: un preset
  creato in italiano si apre anche in inglese e viceversa.

Le stringhe tecniche — formati, sigle, nomi di servizi — restano identiche
nelle due lingue.

---

## Installer bilingue

Il setup chiede la propria lingua (italiano o inglese) e localizza anche le
voci del menu Start, i commenti dei collegamenti e il messaggio che compare su
Windows troppo vecchi. L'installer include anche `README.en.md`.

L'installer **non è firmato** con un certificato commerciale: accanto a ogni
download viene pubblicato l'hash SHA-256.

---

## Verifica senza regressioni

Nuovo `tools/smoke_test.py`. In un solo comando controlla che:

1. `main.py` compili;
2. la finestra si apra e si chiuda;
3. due conversioni dello stesso RAW producano gli stessi pixel.

```bash
python tools/smoke_test.py --raw sample.ARW \
  --expected-pixel-sha256 c4d66c39a9a8d588e16e8930f034db95a24d4a1032d407854833512128e64584
```

L'hash riguarda i **pixel decodificati**, non i byte del JPEG: il file contiene
il nome dell'output in IPTC e un timestamp ICC, quindi due conversioni
corrette non sono byte-identiche.

---

## Cosa non cambia

- Pipeline Y/Cb/Cr, profili di prestazione, preset, LUT, XMP, Smart Batch,
  tethering, Cloud Dispatch e galleria cliente restano identici alla 2.58.2.
- Nessuna nuova dipendenza Python.
- Gli originali restano in sola lettura e non vengono mai modificati.
- Preset e configurazioni salvate restano validi, in entrambe le lingue.

---

## Compatibilità

- **Windows 10/11 x64**, portable o installer.
- **Linux/macOS**: build sperimentale, richiede `python3-tk`.
- EXIF preservato nei formati supportati.
- Configurazioni e flussi di lavoro precedenti restano validi.

---

## Download v2.59.0

- **Portable**: `FranchettiRawConverterPro.exe`
- **Installer**: `Franchetti_Raw_Converter_Setup_v2.59.0.exe`
- **Pack preset**: `presets_pack.zip`
- **Linux x86_64**: `Franchetti_Raw_Converter_2.59.0_Linux_x86_64.tar.gz`

Gli hash SHA-256 sono pubblicati nella pagina della release.

---

## Pacchetto Linux 2.59.0

Il pacchetto compilato per Linux porta lo stesso numero di versione di Windows,
**2.59.0**, e contiene il programma con l'interfaccia inglese completa: finestre
avanzate, analisi file, log e pagina della galleria cliente.

- Costruito su **Linux Mint 22.3 Xfce x86_64**, quindi richiede **glibc 2.39**:
  funziona su Mint 22.x e Ubuntu 24.04 o successivi. Su Ubuntu 22.04 e Debian 12
  l'eseguibile non parte: lì si compila dal sorgente.
- Archivio `--onedir` da scompattare, senza installazione e senza Python di
  sistema: `tar xzf`, si entra nella cartella e si lancia `./FranchettiRawConverterPro`.
- SHA-256: `83edcc447a009b9f0fb8dd7b539dbe0f7c61bf75898456f408bd2786090c5998`
- Non firmato: nessun certificato commerciale, come per Windows.
- Il pacchetto **2.58.2** era stato costruito e provato su Ubuntu 22.04, Debian 12
  e Linux Mint 22.3 da **Sergio Pedone**: le prove su quelle distribuzioni
  restano sue, e il ringraziamento resta nel README e nel sito.

---

## Cronologia

Le note complete delle versioni precedenti sono in
[`CHANGELOG.md`](CHANGELOG.md).

Per assistenza, allega il file `franchetti_log.txt` e descrivi il passaggio che
ha causato il problema.
