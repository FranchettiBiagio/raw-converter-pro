# -*- coding: utf-8 -*-
"""Traduzioni dell'interfaccia di Franchetti Raw Converter Pro.

Le chiavi sono le stringhe italiane originali. Questo ha un vantaggio
pratico: il codice continua a essere leggibile, e se una traduzione manca
l'utente vede l'italiano invece di una chiave tecnica o di una riga vuota.

La lingua predefinita e' l'italiano. Il modulo non legge file esterni: i
cataloghi stanno qui dentro, cosi' la build PyInstaller non ha bisogno di
aggiungere dati e non puo' "perdere" le traduzioni per strada.
"""

from __future__ import annotations

import json
import logging
import os
import re
import sys

LINGUE_SUPPORTATE = ("it", "en")
LINGUA_PREDEFINITA = "it"

_lingua = LINGUA_PREDEFINITA
_mancanti: set[str] = set()


# ---------------------------------------------------------------------------
# Catalogo inglese
# ---------------------------------------------------------------------------
# Solo le stringhe che cambiano davvero. Nomi di formato, sigle e valori
# tecnici (JPEG, sRGB, Telegram, ...) restano identici e non vanno elencati.
CATALOGO_EN: dict[str, str] = {
    # Intestazione e stato
    "FRANCHETTI RAW CONVERTER PRO": "FRANCHETTI RAW CONVERTER PRO",
    "Franchetti Raw Converter Pro v{versione} - Enterprise Suite":
        "Franchetti Raw Converter Pro v{versione} - Enterprise Suite",
    "v{versione}  |  LibRaw  |  Multi-core  |  Wi-Fi FTP e tethering":
        "v{versione}  |  LibRaw  |  Multi-core  |  Wi-Fi FTP and tethering",
    "Batch": "Batch",
    "Wi-Fi FTP": "Wi-Fi FTP",
    "Tethering & Cloud": "Tethering & Cloud",
    "Log": "Log",
    "Lingua / Language:": "Language:",
    "Lingua / Language": "Language",
    "La scelta si applica al prossimo avvio.":
        "The choice is applied at the next start.",
    "La lingua cambierà al prossimo avvio.":
        "The language will change at the next start.",
    "Regolazioni avanzate - Franchetti Raw Converter Pro":
        "Advanced adjustments - Franchetti Raw Converter Pro",
    "Anteprima Prima / Dopo - Franchetti Raw Converter Pro":
        "Before / After Preview - Franchetti Raw Converter Pro",
    "Prestazioni - Franchetti Raw Converter Pro":
        "Performance - Franchetti Raw Converter Pro",
    "Analisi file - Smart Batch": "File analysis - Smart Batch",
    "Nome del preset:": "Preset name:",
    "Mio preset": "My preset",
    "Descrizione (facoltativa):": "Description (optional):",
    "FRC_": "FRC_",
    "_web": "_web",
    "Franchetti": "Franchetti",
    "Telegram": "Telegram",
    "Dropbox": "Dropbox",
    "Ti è utile? Lascia una recensione nello Store - grazie!":
        "Useful? Please leave a Store review - thank you!",
    "Pronto": "Ready",
    "Originale": "Original",
    "Sistema pronto. Seleziona i file RAW e configura le opzioni di conversione.":
        "Ready. Select the RAW files and set the conversion options.",
    "Batch terminato: OK {ok}, errori {errori}, saltati {saltati}{durata}.":
        "Batch finished: OK {ok}, errors {errori}, skipped {saltati}{durata}.",
    # Sorgente / destinazione
    "SORGENTE": "SOURCE",
    "File / Cartella:": "File / Folder:",
    "Cartella oppure file RAW multipli...": "Folder or multiple RAW files...",
    "Seleziona cartella": "Choose folder",
    "Seleziona file RAW": "Choose RAW files",
    "Sottocartelle": "Subfolders",
    "DESTINAZIONE": "DESTINATION",
    "Cartella output:": "Output folder:",
    "Cartella di destinazione...": "Destination folder...",
    "Sfoglia": "Browse",
    # Dimensioni e formato
    "DIMENSIONI E FORMATO": "SIZE AND FORMAT",
    "Lato max (px)": "Long edge (px)",
    "misura pronta o valore (0 = originale)": "preset or value (0 = original)",
    "Qualità": "Quality",
    "Formato": "Format",
    "Spazio colore": "Color space",
    "WB fotocamera": "Camera WB",
    "Preserva EXIF": "Preserve EXIF",
    "PIÙ LUMINOSA (BETA)": "BRIGHTER (BETA)",
    "RIMUOVI GRANA (AUTO ISO)": "REMOVE GRAIN (AUTO ISO)",
    "PRESTAZIONI: Bilanciato - automatico": "PERFORMANCE: Balanced - automatic",
    # Anteprima
    "ANTEPRIMA PRIMA / DOPO": "BEFORE / AFTER PREVIEW",
    "Seleziona una sorgente per vedere l'anteprima.":
        "Choose a source to see the preview.",
    "PRIMA": "BEFORE",
    "DOPO": "AFTER",
    "APRI ANTEPRIMA GRANDE": "OPEN LARGE PREVIEW",
    # Azioni principali
    "AVANZATE  ▸  slider completi, nomi, watermark, preset":
        "ADVANCED  ▸  full sliders, names, watermark, presets",
    "AVVIA CONVERSIONE BATCH": "START BATCH CONVERSION",
    "ANNULLA": "CANCEL",
    "ANALIZZA FILE": "ANALYZE FILES",
    "Usa correzioni per file": "Use per-file corrections",
    "In attesa": "Waiting",
    "Apri cartella output": "Open output folder",
    # Correzioni rapide
    "CORREZIONI RAPIDE": "QUICK CORRECTIONS",
    "Cumulative e reversibili: l'anteprima si aggiorna subito.":
        "Cumulative and reversible: the preview updates immediately.",
    "Proteggi luci attivo": "Highlight protection on",
    "CONTRASTO NATURALE": "NATURAL CONTRAST",
    "SALVA LUCI": "SAVE HIGHLIGHTS",
    "LUCI PROTETTE ✓": "HIGHLIGHTS PROTECTED ✓",
    "COLORE PIÙ RICCO": "RICHER COLOR",
    "SOVRAESPOSTA": "OVEREXPOSED",
    "SOTTOESPOSTA": "UNDEREXPOSED",
    "ANNULLA CORREZIONI": "RESET CORRECTIONS",
    # Regolazioni avanzate
    "REGOLAZIONI AVANZATE": "ADVANCED ADJUSTMENTS",
    "Sviluppo, nomi file, watermark e preset. Le modifiche si vedono nell'anteprima.":
        "Development, file names, watermark and presets. Changes appear in the preview.",
    "Chiudi": "Close",
    "CURVA TONALE E SPLIT TONING": "TONE CURVE AND SPLIT TONING",
    "Curva tonale:": "Tone curve:",
    "LUT 3D (.cube):": "3D LUT (.cube):",
    "Nessuna LUT": "No LUT",
    "Scegli": "Choose",
    "Rimuovi": "Remove",
    "NOMI FILE E SOVRASCRITTURA": "FILE NAMES AND OVERWRITE",
    "Mantieni nome originale": "Keep original name",
    "Prefisso:": "Prefix:",
    "Suffisso:": "Suffix:",
    "Se esiste:": "If it exists:",
    "WATERMARK": "WATERMARK",
    "Applica testo": "Apply text",
    "Testo watermark": "Watermark text",
    "Font (px):": "Font (px):",
    "Posizione:": "Position:",
    "Logo PNG:": "PNG logo:",
    "Nessun logo": "No logo",
    "Carica": "Load",
    "Autore (EXIF):": "Author (EXIF):",
    "PRESET E CONFIGURAZIONE": "PRESETS AND CONFIGURATION",
    "Preset integrati e personali. Solo look, mai percorsi o cloud.":
        "Built-in and personal presets. Look only, never paths or cloud.",
    "Salva preset": "Save preset",
    "Importa": "Import",
    "Esporta": "Export",
    "Elimina": "Delete",
    "Importa XMP (beta)": "Import XMP (beta)",
    "Apri cartella preset": "Open presets folder",
    "Salva config": "Save config",
    "Carica config": "Load config",
    "Ripristina tutti i parametri di sviluppo": "Reset all development settings",
    # Wi-Fi FTP
    "Anteprima": "Preview",
    "Seleziona prima una sorgente con almeno un file RAW o un'immagine.":
        "First choose a source with at least one RAW file or image.",
    "RICEZIONE WI-FI FTP": "WI-FI FTP RECEIVING",
    "Spento. Accendi l'interruttore per ricevere le foto.":
        "Off. Turn the switch on to receive photos.",
    "ACCENDI WI-FI FTP": "TURN WI-FI FTP ON",
    "DATI PER LA FOTOCAMERA": "CAMERA SETTINGS",
    "Inserisci questi dati nel menu FTP della fotocamera.":
        "Enter these values in the camera's FTP menu.",
    "COPIA DATI": "COPY SETTINGS",
    "APRI ANTEPRIME": "OPEN PREVIEWS",
    "APRI GALLERIA": "OPEN GALLERY",
    "COSA SCRIVE SOPRA LE FOTO": "WHAT IS WRITTEN ON THE PHOTOS",
    "Aggiungi copyright/watermark (in basso a destra)":
        "Add copyright/watermark (bottom right)",
    "Scrivi copyright nei metadati EXIF/IPTC (anche nel batch)":
        "Write copyright into EXIF/IPTC metadata (also in batches)",
    "Crea la galleria cliente con le caselle di selezione":
        "Create the client gallery with selection checkboxes",
    "Invia automaticamente le anteprime ai cloud attivi (Telegram/Dropbox)":
        "Automatically send previews to active clouds (Telegram/Dropbox)",
    "Il nome del file originale viene sempre scritto in basso a sinistra. Il testo del copyright si imposta in AVANZATE; se e' vuoto viene usato © Franchetti <anno>. La galleria salva un file index.html che il cliente apre con doppio clic.":
        "The original file name is always written at the bottom left. The copyright text is set in ADVANCED; if empty, © Franchetti <year> is used. The gallery saves an index.html file that the client opens by double-clicking.",
    "CARTELLA ORIGINALI": "ORIGINALS FOLDER",
    "CARTELLA ANTEPRIME": "PREVIEWS FOLDER",
    "CARTELLA GALLERIA": "GALLERY FOLDER",
    "COME FUNZIONA (IN 3 PASSI)": "HOW IT WORKS (IN 3 STEPS)",
    "1) Accendi il Wi-Fi FTP: il PC resta in ascolto sulla rete locale.\n2) Nella fotocamera apri il trasferimento FTP e inserisci IP, porta, utente e password qui sopra.\n3) Scatta e invia: appena il file arriva, il programma sviluppa il RAW, riduce il lato lungo a 2000 px e salva il JPEG pronto per il cliente in Anteprime_Cliente. L'originale non viene toccato.":
        "1) Turn Wi-Fi FTP on: the PC listens on the local network.\n2) On the camera, open FTP transfer and enter the IP, port, user and password shown above.\n3) Shoot and send: as soon as the file arrives, the program develops the RAW, resizes the long edge to 2000 px and saves the client-ready JPEG in Anteprime_Cliente. The original is never touched.",
    "Compatibilita': Nikon, Canon, Fujifilm e molti modelli Sony con trasferimento FTP integrato possono inviare direttamente. I modelli senza client FTP nella fotocamera non possono farlo da soli: in quel caso usa l'app del produttore o la scheda, oppure la cartella monitorata in 'Tethering & Cloud'. Il Bluetooth non trasferisce RAW di alta qualita' in modo universale: non lo simuliamo.":
        "Compatibility: Nikon, Canon, Fujifilm and many Sony models with built-in FTP transfer can send directly. Models without an FTP client in the camera cannot do it alone: in that case use the manufacturer's app or the card, or the monitored folder in 'Tethering & Cloud'. Bluetooth does not transfer high-quality RAW files universally: we do not pretend it does.",
    "AVVIO IN CORSO...": "STARTING...",
    "ARRESTO IN CORSO...": "STOPPING...",
    "Cartella": "Folder",
    "Galleria": "Gallery",
    "SPEGNI WI-FI FTP": "TURN WI-FI FTP OFF",
    # Tethering
    "TETHERAGGIO MULTI-MARCA - SONY WI-FI DIRETTO":
        "MULTI-BRAND TETHERING - SONY WI-FI DIRECT",
    "SONY (A7S e modelli compatibili con Smart Remote Control):\n1) Apri l'app 'Smart Remote Control' sulla fotocamera.\n2) Collega il PC alla rete Wi-Fi della fotocamera (DIRECT-xxxx).\n3) Premi CONNETTI FOTOCAMERA, poi SCATTA E SCARICA.\nLa fotocamera non invia da sola le foto al PC: e' il programma a comandarla.":
        "SONY (A7S and models compatible with Smart Remote Control):\n1) Open the 'Smart Remote Control' app on the camera.\n2) Connect the PC to the camera's Wi-Fi network (DIRECT-xxxx).\n3) Press CONNECT CAMERA, then SHOOT AND DOWNLOAD.\nThe camera does not send photos to the PC by itself: the program controls it.",
    "Fotocamera non connessa": "Camera not connected",
    "CONNETTI FOTOCAMERA": "CONNECT CAMERA",
    "DIAGNOSI": "DIAGNOSTICS",
    "SCATTA E SCARICA": "SHOOT AND DOWNLOAD",
    "ALTRI MARCHI: CANON, NIKON, FUJIFILM, PANASONIC, OM SYSTEM, LEICA":
        "OTHER BRANDS: CANON, NIKON, FUJIFILM, PANASONIC, OM SYSTEM, LEICA",
    "Collega la fotocamera via USB e usa il software di tethering del produttore: Canon EOS Utility, Nikon NX Tether/Transfer 2, Fujifilm X Acquire, Panasonic Lumix Tether, OM Capture, Leica Tethered. Imposta come destinazione la cartella monitorata qui sotto: la conversione parte da sola a ogni scatto. Funziona anche con qualsiasi altra marca che salvi su cartella locale, scheda o rete.":
        "Connect the camera via USB and use the manufacturer's tethering software: Canon EOS Utility, Nikon NX Tether/Transfer 2, Fujifilm X Acquire, Panasonic Lumix Tether, OM Capture, Leica Tethered. Set the monitored folder below as the destination: conversion starts automatically on every shot. It also works with any other brand that saves to a local folder, card or network.",
    "HOT-FOLDER MULTI-MARCA (CARTELLA MONITORATA)":
        "MULTI-BRAND HOT FOLDER (MONITORED FOLDER)",
    "Scegli la cartella in cui Canon EOS Utility, Nikon Transfer 2, Fujifilm X Acquire, Panasonic Lumix Tether, Sony Imaging Edge Desktop o un'altra app salvano gli scatti. Va bene anche una cartella sincronizzata (Google Drive/Dropbox) o di rete.":
        "Choose the folder where Canon EOS Utility, Nikon Transfer 2, Fujifilm X Acquire, Panasonic Lumix Tether, Sony Imaging Edge Desktop or another app saves shots. A synced folder (Google Drive/Dropbox) or network folder also works.",
    "Cartella fotocamera:": "Camera folder:",
    "Cartella da monitorare (es. cartella sincronizzata)":
        "Folder to monitor (e.g. a synced folder)",
    "Cartella output tethering": "Tethering output folder",
    "AVVIA MONITORAGGIO CARTELLA": "START FOLDER MONITORING",
    "CREDENZIALI CLOUD": "CLOUD CREDENTIALS",
    "Google Drive (non attivo)": "Google Drive (not active)",
    "Meta FB/IG (non attivo)": "Meta FB/IG (not active)",
    "SwissTransfer (non attivo)": "SwissTransfer (not active)",
    "Google Drive API Key / Folder ID (non attivo)":
        "Google Drive API Key / Folder ID (not active)",
    "Meta Access Token (FB/IG) (non attivo)":
        "Meta Access Token (FB/IG) (not active)",
    "Meta Account ID (non attivo)": "Meta Account ID (not active)",
    "SwissTransfer Email (non attivo)": "SwissTransfer Email (not active)",
    "Telegram Bot Token": "Telegram Bot Token",
    # Valori mostrati nelle tendine. Il valore interno resta in italiano:
    # la traduzione e' solo l'etichetta visibile.
    "Lineare": "Linear",
    "Media": "Medium",
    "Forte": "Strong",
    "Contrasto Alto": "High Contrast",
    "Schiarisci": "Brighten",
    "Scurisci": "Darken",
    "Rinomina": "Rename",
    "Sovrascrivi": "Overwrite",
    "Salta": "Skip",
    "Basso a destra": "Bottom right",
    "Basso a sinistra": "Bottom left",
    "Alto a destra": "Top right",
    "Alto a sinistra": "Top left",
    "Centro": "Center",
    "Veloce": "Fast",
    "Bilanciato": "Balanced",
    "Massima qualità": "Maximum quality",
    "Personalizzato": "Custom",
    # Nomi dei preset integrati: restano chiavi interne, cambia solo l'etichetta.
    "Web / Social": "Web / Social",
    "Stampa Fine Art": "Fine Art Print",
    "Archivio JPEG": "JPEG Archive",
    "Ritratto": "Portrait",
    "Paesaggio": "Landscape",
    "Bianco e Nero": "Black and White",
    "JPEG leggero e pulito per web e social, lato lungo 2048 px.":
        "Light, clean JPEG for web and social, 2048 px long edge.",
    "TIFF a piena risoluzione, contrasto misurato per la stampa.":
        "Full-resolution TIFF with contrast tuned for print.",
    "JPEG a piena risoluzione con EXIF conservati, per l'archivio.":
        "Full-resolution JPEG with EXIF preserved, for archiving.",
    "Toni morbidi e pelle naturale, con ombre appena aperte.":
        "Soft tones and natural skin, with gently opened shadows.",
    "Paesaggio: micro-contrasto e verdi/blu piu' presenti, senza plastica.":
        "Landscape: micro-contrast and stronger greens/blues, without a plastic look.",
    "Micro-contrasto e verdi/blu piu' presenti, senza plastica.":
        "Micro-contrast and stronger greens/blues, without a plastic look.",
    "Conversione monocromatica con contrasto deciso e dettaglio.":
        "Monochrome conversion with firm contrast and detail.",
    "Tethering multi-marca e distribuzione Cloud":
        "Multi-brand tethering and Cloud delivery",
    "Sviluppo, nomi, watermark e preset":
        "Development, file names, watermark and presets",
    # Regolazioni avanzate: sezioni ed etichette degli slider
    "ESPOSIZIONE E BILANCIAMENTO": "EXPOSURE AND BALANCE",
    "Esposizione (EV)": "Exposure (EV)",
    "Temperatura": "Temperature",
    "Tinta (verde/magenta)": "Tint (green/magenta)",
    "TONI": "TONES",
    "Luci": "Highlights",
    "Ombre": "Shadows",
    "Bianchi": "Whites",
    "Neri": "Blacks",
    "Contrasto (curva sigmoide)": "Contrast (sigmoid curve)",
    "COLORE": "COLOR",
    "Vivacità selettiva": "Selective vibrance",
    "Saturazione": "Saturation",
    "Saturazione rossi": "Red saturation",
    "Saturazione verdi": "Green saturation",
    "Saturazione blu": "Blue saturation",
    "DETTAGLIO E NITIDEZZA": "DETAIL AND SHARPNESS",
    "Chiarezza (micro-contrasto)": "Clarity (micro-contrast)",
    "Dehaze (rimozione velo)": "Dehaze (haze removal)",
    "Nitidezza (quantità)": "Sharpness (amount)",
    "Nitidezza (raggio)": "Sharpness (radius)",
    "Riduzione rumore luminanza": "Luminance noise reduction",
    "Riduzione rumore colore": "Color noise reduction",
    "EFFETTI": "EFFECTS",
    "Vignettatura (- scura / + schiarisci)": "Vignette (- darken / + brighten)",
    "Grana": "Grain",
    "Split toning ombre (intensità)": "Split toning shadows (intensity)",
    "Split toning luci (intensità)": "Split toning highlights (intensity)",
    "Colore ombre": "Shadow color",
    "Colore luci": "Highlight color",
    "Intensità LUT": "LUT intensity",
    "GRANA RIMOSSA (AUTO ISO) ✓": "GRAIN REMOVED (AUTO ISO) ✓",
    "Tutti i core logici e denoise leggero: il batch finisce prima, con file leggermente meno rifiniti.":
        "All logical cores and light denoise: the batch finishes sooner, with slightly less polished files.",
    "Core fisici, denoise e nitidezza predefiniti: il miglior compromesso tra tempo e qualita'.":
        "Physical cores, default denoise and sharpening: the best compromise between time and quality.",
    "Core fisici, denoise e nitidezza piu' curati: piu' lento, pensato per stampe e consegne finali.":
        "Physical cores, more careful denoise and sharpening: slower, intended for prints and final deliveries.",
    "Seleziona una cartella o un file: l'anteprima mostra il primo file.":
        "Choose a folder or file: the preview shows the first file.",
    "File: {nome} - caricamento anteprima...": "File: {nome} - loading preview...",
    "Anteprima non disponibile: {errore}": "Preview unavailable: {errore}",
    "{nome} - anteprima rapida {larghezza}x{altezza} px (l'originale non viene modificato).":
        "{nome} - quick preview {larghezza}x{altezza} px (the original is not modified).",
    "Avvio del server Wi-Fi...": "Starting Wi-Fi server...",
    "Spegnimento del server Wi-Fi...": "Stopping Wi-Fi server...",
    "Wi-Fi non attivo: {errore}": "Wi-Fi not active: {errore}",
    "Wi-Fi attivo! Invia le foto dalla fotocamera.":
        "Wi-Fi active! Send photos from the camera.",
    "Spento. La porta 2121 e' libera.": "Off. Port 2121 is free.",
    "Fotocamera pronta ({n} funzioni disponibili)":
        "Camera ready ({n} functions available)",
    "Connessa ma non pronta: apri Smart Remote Control e riprova":
        "Connected but not ready: open Smart Remote Control and try again",
    "Scatto non riuscito: vedi il tab Log":
        "Shot failed: see the Log tab",
    "PRESTAZIONI: {profilo} - automatico (max {processi})":
        "PERFORMANCE: {profilo} - automatic (max {processi})",
    "PRESTAZIONI: {profilo} - {processi} processi":
        "PERFORMANCE: {profilo} - {processi} processes",
    "Misurato: {media}s per file ({n} file di prova, 1 processo), ~{velocita} file/min.":
        "Measured: {media}s per file ({n} test files, 1 process), ~{velocita} files/min.",
    "Analisi annullata - file letti: {ok}, errori: {errori}":
        "Analysis cancelled - files read: {ok}, errors: {errori}",
    "Analisi completata: {ok} file, {da_correggere} da correggere, {puliti} già corrette, {critici} critici":
        "Analysis complete: {ok} files, {da_correggere} to correct, {puliti} already correct, {critici} critical",
    ", {errori} errori": ", {errori} errors",
    "{indice} / {totale}  -  OK: {ok}  Errori: {errori}":
        "{indice} / {totale}  -  OK: {ok}  Errors: {errori}",
    "  Saltati: {saltati}": "  Skipped: {saltati}",
    "  -  {velocita} file/min": "  -  {velocita} files/min",
    "  -  ETA {durata}": "  -  ETA {durata}",
    "Annullato - OK: {ok}, Errori: {errori}{durata}":
        "Cancelled - OK: {ok}, Errors: {errori}{durata}",
    "Completato - OK: {ok}, Errori: {errori}{durata}":
        "Completed - OK: {ok}, Errors: {errori}{durata}",
    ", Saltati: {saltati}": ", Skipped: {saltati}",
    "Personalizzato: i valori restano quelli attuali.":
        "Custom: the current values are kept.",
    "integrato": "built-in",
    "tuo preset": "your preset",
    "Nessuna descrizione.": "No description.",
    "{origine} - {descrizione}": "{origine} - {descrizione}",
    "Telegram Chat ID": "Telegram Chat ID",
    "Dropbox Access Token": "Dropbox Access Token",
    "Scatta, invia via Wi-Fi, ricevi l'anteprima pronta":
        "Shoot, send over Wi-Fi, get the preview ready",
    "Telegram e Dropbox sono operativi. Google Drive, Meta e SwissTransfer sono predisposti ma non ancora attivi: l'invio viene saltato senza errori.":
        "Telegram and Dropbox are active. Google Drive, Meta and SwissTransfer are prepared but not active yet: sending is skipped without errors.",
    "Svuota log": "Clear log",
    "Salva log su file": "Save log to file",
    # Dialoghi
    "Testo": "Text",
    "Errore": "Error",
    # Messaggi dinamici (f-string diventate modelli con segnaposto)
    "IP: {ip}    Porta: {porta}": "IP: {ip}    Port: {porta}",
    "Utente: {utente}    Password: {password}": "User: {utente}    Password: {password}",
    "Non riesco ad aprire:\n{percorso}\n\n{errore}":
        "Cannot open:\n{percorso}\n\n{errore}",
    "Non riesco a creare la galleria:\n{html}\n\n{errore}":
        "Cannot create the gallery:\n{html}\n\n{errore}",
    "Galleria creata in:\n{html}\n\n{errore}":
        "Gallery created in:\n{html}\n\n{errore}",
    "Impossibile salvare il log:\n{errore}": "Cannot save the log:\n{errore}",
    "Il preset '{nome}' non e' piu' disponibile.":
        "Preset '{nome}' is no longer available.",
    "Salvataggio non riuscito:\n{errore}": "Save failed:\n{errore}",
    "Esportazione non riuscita:\n{errore}": "Export failed:\n{errore}",
    "Importazione non riuscita:\n{errore}": "Import failed:\n{errore}",
    "Eliminare il preset '{nome}'?\nQuesta azione non tocca le foto.":
        "Delete preset '{nome}'?\nThis does not touch your photos.",
    "Eliminazione non riuscita:\n{errore}": "Delete failed:\n{errore}",
    "Impossibile aprire la cartella:\n{errore}":
        "Cannot open the folder:\n{errore}",
    "Salvataggio non riuscito:\n{e}": "Save failed:\n{e}",
    "Caricamento non riuscito:\n{e}": "Load failed:\n{e}",
    "Impossibile creare la cartella di destinazione:\n{e}":
        "Cannot create the destination folder:\n{e}",
    "Benchmark non riuscito: {errore}": "Benchmark failed: {errore}",
    "Analisi 0 / {totale}": "Analysis 0 / {totale}",
    "Analisi {indice} / {totale}  -  OK: {ok}  Errori: {errori}":
        "Analysis {indice} / {totale}  -  OK: {ok}  Errors: {errori}",
    "0 / {totale}": "0 / {totale}",
    "Monitoraggio attivo: {cartella}": "Monitoring active: {cartella}",
    "USA TUTTI I CORE ({fisici} fisici / {logici} logici)":
        "USE ALL CORES ({fisici} physical / {logici} logical)",
    "CPU: {fisici} fisici / {logici} logici    RAM libera: {ram} GB":
        "CPU: {fisici} physical / {logici} logical    Free RAM: {ram} GB",
    "Stima per {numero_file} file: ~{durata} ({velocita} file/min, {dettaglio}).":
        "Estimate for {numero_file} files: ~{durata} ({velocita} file/min, {dettaglio}).",
    "Piano Smart Batch: {numero_file} file analizzati, {correzioni} con correzioni suggerite":
        "Smart Batch plan: {numero_file} files analyzed, {correzioni} with suggested corrections",
    "File RAW": "RAW files",
    "Immagini": "Images",
    "Tutti i file": "All files",
    "Seleziona logo PNG": "Choose PNG logo",
    "Immagini PNG": "PNG images",
    "Attenzione": "Warning",
    "Seleziona prima una cartella di destinazione valida.":
        "First choose a valid destination folder.",
    "Cartella output": "Output folder",
    "Preset non trovato": "Preset not found",
    "Includere anche formato, dimensioni e qualita' di output?\n\nSe scegli No, il preset cambiera' solo il look della foto.":
        "Include output format, size and quality too?\n\nIf you choose No, the preset will only change the photo's look.",
    "Errore preset": "Preset error",
    "Esporta preset": "Export preset",
    "Seleziona prima un preset nell'elenco.": "First select a preset in the list.",
    "Preset Franchetti": "Franchetti presets",
    "Preset o pacchetto": "Preset or package",
    "Import preset": "Import preset",
    "Elimina preset": "Delete preset",
    "Seleziona prima un preset personale.": "First select a personal preset.",
    "I preset integrati non si eliminano. Puoi duplicarli e modificare la copia.":
        "Built-in presets cannot be deleted. You can duplicate them and edit the copy.",
    "Preset Lightroom XMP": "Lightroom XMP preset",
    "Import XMP": "Import XMP",
    "Import XMP (beta)": "Import XMP (beta)",
    "Cartella preset": "Presets folder",
    "LUT 3D .cube": "3D LUT .cube",
    "Configurazione JSON": "JSON configuration",
    # Prestazioni
    "PRESTAZIONI ADATTIVE": "ADAPTIVE PERFORMANCE",
    "Il programma misura i core, la RAM e (con il benchmark) i tuoi file reali. Gli originali non vengono mai modificati.":
        "The program measures cores, RAM and (with the benchmark) your real files. Originals are never modified.",
    "Profilo": "Profile",
    "Numero processi automatico": "Automatic process count",
    "Processi": "Processes",
    "Automatico rispetta RAM libera e core fisici/logici. Oltre i core fisici il guadagno e' minimo e la RAM sale.":
        "Automatic respects free RAM and physical/logical cores. Beyond physical cores the gain is minimal and RAM use rises.",
    "BENCHMARK SUI MIEI FILE": "BENCHMARK ON MY FILES",
    "Mai eseguito: la stima usa valori prudenti.":
        "Never run: the estimate uses conservative values.",
    "Stima: esegui il benchmark per misurare il tempo reale sui tuoi file e sul tuo PC.":
        "Estimate: run the benchmark to measure real time on your files and PC.",
    "Benchmark": "Benchmark",
    "Seleziona prima una cartella o dei file RAW.":
        "First choose a folder or RAW files.",
    "Nessun file RAW o immagine trovato nella sorgente.":
        "No RAW file or image found in the source.",
    "BENCHMARK IN CORSO...": "BENCHMARK RUNNING...",
    "Sto elaborando 1-2 file reali in una cartella temporanea...":
        "Processing 1-2 real files in a temporary folder...",
    "RIPETI BENCHMARK": "RUN BENCHMARK AGAIN",
    # Analisi e batch
    "Analisi": "Analysis",
    "Attendi la fine della conversione in corso.":
        "Wait for the current conversion to finish.",
    "L'analisi dei file è già in corso.": "File analysis is already running.",
    "Sorgente mancante": "Source missing",
    "Seleziona una cartella o dei file RAW da analizzare.":
        "Choose a folder or RAW files to analyze.",
    "Nessun file": "No files",
    "Nessun file RAW o immagine trovato nella sorgente selezionata.":
        "No RAW file or image found in the selected source.",
    "Analisi file in corso...": "Analyzing files...",
    "Nessun file analizzato. Controlla la sorgente e riprova.":
        "No files analyzed. Check the source and try again.",
    "Le correzioni sono conservative e per-file. I dettagli già completamente bruciati non sono recuperabili. Deseleziona «Usa correzioni per file» nel tab Batch per ignorarle.":
        "Corrections are conservative and per-file. Detail that is already completely blown out cannot be recovered. Uncheck \"Use per-file corrections\" in the Batch tab to ignore them.",
    "Batch": "Batch",
    "Una conversione è già in corso.": "A conversion is already running.",
    "Attendi la fine dell'analisi dei file.": "Wait for file analysis to finish.",
    "Seleziona una cartella o dei file RAW.": "Choose a folder or RAW files.",
    "Destinazione mancante": "Destination missing",
    "Seleziona la cartella di destinazione.": "Choose the destination folder.",
    "Conversione in corso...": "Converting...",
    "Annullamento analisi in corso...": "Cancelling analysis...",
    "Annullamento in corso...": "Cancelling...",
    "Monitoraggio disattivato": "Monitoring off",
    "Hot-folder": "Hot folder",
    "Seleziona una cartella Wi-Fi valida da monitorare.":
        "Choose a valid Wi-Fi folder to monitor.",
    "DISATTIVA MONITORAGGIO": "STOP MONITORING",
    "Sony Wi-Fi": "Sony Wi-Fi",
    "Prima premi CONNETTI FOTOCAMERA e attendi la conferma di connessione.":
        "First press CONNECT CAMERA and wait for the connection confirmation.",
    "Selezione cliente": "Client selection",
    "Spunta le foto che vuoi e premi «Copia selezione». Il fotografo ricevera' l'elenco dei nomi.":
        "Tick the photos you want and press «Copy selection». The photographer will receive the list of names.",
    "Spunta le foto che vuoi e premi «Copia selezione». Sessione {sessione}.":
        "Tick the photos you want and press «Copy selection». Session {sessione}.",
    "Seleziona tutte": "Select all",
    "Deseleziona": "Deselect",
    "Copia selezione": "Copy selection",
    "Scarica elenco .txt": "Download list .txt",
    "selezionate": "selected",
    "Copia non riuscita. Elenco:": "Copy failed. List:",
    "Nessuna foto selezionata.": "No photos selected.",
    "nomi copiati negli appunti.": "names copied to the clipboard.",
    "selezione_foto.txt": "selection.txt",
    "Le anteprime compariranno qui appena la fotocamera invia i primi scatti.":
        "Thumbnails will appear here as soon as the camera sends the first shots.",
    "File": "File",
    "Stato": "Status",
    "Motivo": "Reason",
    "EV": "EV",
    "Contr.": "Contrast",
    "Colore": "Color",
    "Rumore": "Noise",
    "CORREGGI": "FIX",
    "CRITICO": "CRITICAL",
    "ERRORE": "ERROR",
    "OK": "OK",
    "sottoesposta": "underexposed",
    "sovraesposta": "overexposed",
    "luci da proteggere": "highlights to protect",
    "ombre chiuse": "clipped shadows",
    "contrasto basso": "low contrast",
    "contrasto alto": "high contrast",
    "colore spento": "flat colour",
    "colore migliorabile": "colour can be improved",
    "rumore alto": "high noise",
    "Già bilanciata": "Already balanced",
    "Analisi non disponibile": "Analysis unavailable",
    "Analisi Smart Batch avviata: {numero} file. Nessun file verrà modificato.":
        "Smart Batch analysis started: {numero} files. No file will be modified.",
    "Analisi Smart Batch non riuscita: {errore}":
        "Smart Batch analysis failed: {errore}",
    "Attenzione: le alte luci già completamente bruciate non contengono dettaglio e non possono essere recuperate.":
        "Careful: highlights that are completely burnt contain no detail and cannot be recovered.",
    "Analisi non riuscita su {nome}: {errore}":
        "Analysis failed on {nome}: {errore}",
    "Elaborazione sequenziale: batch piccolo, il pool multi-processo costerebbe piu' del lavoro risparmiato.":
        "Sequential processing: small batch, a multi-process pool would cost more than the work it saves.",
    "Elaborazione sequenziale.": "Sequential processing.",
    "Il batch usa i thread invece di processi separati: su Linux l'eseguibile impacchettato non e' affidabile con il multiprocessing.":
        "The batch uses threads instead of separate processes: on Linux the packaged executable is not reliable with multiprocessing.",
    "Batch annullato dall'utente.": "Batch cancelled by the user.",
    "Smart Batch: nessuna analisi valida per i file selezionati; uso le impostazioni globali.":
        "Smart Batch: no valid analysis for the selected files; using the global settings.",
    "Bilanciamento automatico della luminosita' e vividezza applicati":
        "Automatic brightness and vividness applied",
    "LUT rimossa.": "LUT removed.",
    "Wi-Fi FTP: copyright attivo.": "Wi-Fi FTP: copyright on.",
    "Wi-Fi FTP: copyright disattivato.": "Wi-Fi FTP: copyright off.",
    "Copyright nei metadati EXIF/IPTC attivo.":
        "Copyright in EXIF/IPTC metadata on.",
    "Copyright nei metadati EXIF/IPTC disattivato.":
        "Copyright in EXIF/IPTC metadata off.",
    "Galleria cliente attiva.": "Client gallery on.",
    "Galleria cliente disattivata.": "Client gallery off.",
    "Invio automatico ai cloud attivo.": "Automatic cloud dispatch on.",
    "Invio automatico ai cloud disattivato.": "Automatic cloud dispatch off.",
    "Dati Wi-Fi FTP copiati negli appunti.":
        "Wi-Fi FTP details copied to the clipboard.",
    "Correzioni rapide annullate: parametri ripristinati.":
        "Quick corrections reset: parameters restored.",
    "Nessuna correzione rapida da annullare.": "No quick correction to reset.",
    "Protezione luci attiva.": "Highlight protection on.",
    "Protezione luci disattivata.": "Highlight protection off.",
    "Parametri di sviluppo ripristinati ai valori di default.":
        "Development parameters restored to defaults.",
    "Processi: automatici (RAM e core).": "Processes: automatic (RAM and cores).",
    "Monitoraggio cartella disattivato.": "Folder monitoring off.",
    "Richiesto annullamento dell'analisi...": "Analysis cancellation requested...",
    "Richiesto annullamento del batch...": "Batch cancellation requested...",
    "Sony: ricerca della fotocamera in corso...": "Sony: searching for the camera...",
    "Sony: connessione riuscita. Usa SCATTA E SCARICA.":
        "Sony: connected. Use SHOOT AND DOWNLOAD.",
    "Sony: la fotocamera e' raggiungibile ma non e' in modalita' remota. Sulla A7S apri Smart Remote Control e premi di nuovo CONNETTI.":
        "Sony: the camera is reachable but not in remote mode. On the A7S open Smart Remote Control and press CONNECT again.",
    "Sony: controlla di essere collegato al Wi-Fi DIRECT-xxxx:ILCE-7S e che l'app Smart Remote Control sia aperta sulla fotocamera.":
        "Sony: check that you are connected to Wi-Fi DIRECT-xxxx:ILCE-7S and that the Smart Remote Control app is open on the camera.",
    "Sony: scatto in corso...": "Sony: shooting...",
}


def _cartella_dati() -> str:
    if os.name == "nt":
        base = os.environ.get("APPDATA") or os.path.expanduser("~")
    elif sys.platform == "darwin":
        base = os.path.join(os.path.expanduser("~"), "Library", "Application Support")
    else:
        base = os.environ.get("XDG_DATA_HOME") or os.path.join(
            os.path.expanduser("~"), ".local", "share"
        )
    return os.path.join(base, "FranchettiRawConverterPro")


def file_impostazioni() -> str:
    return os.path.join(_cartella_dati(), "impostazioni.json")


def lingua_da_sistema() -> str:
    """Lingua dell'interfaccia dedotta dal sistema, senza chiedere nulla."""
    if os.name == "nt":
        try:
            import ctypes

            # LANGID: 0x0410 italiano, 0x0409 inglese. Non usiamo la lingua
            # della tastiera (che sarebbe sbagliata per un utente bilingue).
            langid = ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0xFFFF
            if langid == 0x0410:
                return "it"
            if langid:
                return "en"
        except Exception:
            pass
    for variabile in ("LC_ALL", "LC_MESSAGES", "LANG"):
        valore = os.environ.get(variabile, "")
        if valore.lower().startswith("it"):
            return "it"
        if valore.lower().startswith("en"):
            return "en"
    return LINGUA_PREDEFINITA


def carica_lingua() -> str:
    """Legge la scelta salvata; al primo avvio usa la lingua di Windows."""
    percorso = file_impostazioni()
    try:
        with open(percorso, "r", encoding="utf-8") as file:
            dati = json.load(file)
        if isinstance(dati, dict) and isinstance(dati.get("lingua"), str):
            candidata = dati["lingua"].strip().lower()
            if candidata in LINGUE_SUPPORTATE:
                return candidata
    except FileNotFoundError:
        pass
    except Exception as errore:
        logging.warning("Impostazioni non leggibili (%s): %s", percorso, errore)
    return lingua_da_sistema()


def salva_lingua(lingua: str) -> None:
    """Salva la lingua senza perdere le altre preferenze."""
    percorso = file_impostazioni()
    dati = {}
    try:
        with open(percorso, "r", encoding="utf-8") as file:
            esistente = json.load(file)
        if isinstance(esistente, dict):
            dati = esistente
    except Exception:
        pass
    dati["lingua"] = set_lingua(lingua)
    try:
        os.makedirs(os.path.dirname(percorso), exist_ok=True)
        with open(percorso, "w", encoding="utf-8") as file:
            json.dump(dati, file, ensure_ascii=False, indent=2)
    except Exception as errore:
        logging.warning("Impossibile salvare la lingua in %s: %s", percorso, errore)


def inizializza_lingua() -> str:
    """Da chiamare una volta all'avvio, prima di costruire la finestra."""
    return set_lingua(carica_lingua())


def lingue_supportate() -> tuple[str, ...]:
    return LINGUE_SUPPORTATE


def lingua_attuale() -> str:
    return _lingua


def set_lingua(lingua: str | None) -> str:
    """Imposta la lingua. Un valore sconosciuto torna all'italiano."""
    global _lingua
    candidata = (lingua or "").strip().lower().replace("_", "-")
    if candidata.startswith("it"):
        candidata = "it"
    elif candidata.startswith("en"):
        candidata = "en"
    else:
        candidata = LINGUA_PREDEFINITA
    _lingua = candidata
    return _lingua


def valore_interno(etichetta: str, valori: tuple[str, ...] | list[str]) -> str:
    """Riporta l'etichetta tradotta al valore interno italiano.

    Serve per le tendine: l'utente vede "Linear", ma il programma continua a
    salvare "Lineare" nei preset e nei file di configurazione.
    """
    for valore in valori:
        if t(valore) == etichetta:
            return valore
    return etichetta


def t(testo: str, **valori) -> str:
    """Traduce una stringa italiana.

    Se la lingua e' italiana, o se la traduzione manca, restituisce la
    stringa originale. I segnaposto si passano come argomenti nominati:
    ``t("File: {n}", n=3)``.
    """
    if _lingua == "it":
        valore = testo
    else:
        valore = CATALOGO_EN.get(testo)
        if valore is None:
            if testo not in _mancanti:
                _mancanti.add(testo)
                logging.warning("Traduzione mancante (%s): %s", _lingua, testo[:80])
            valore = testo
    if valori:
        try:
            valore = valore.format(**valori)
        except (KeyError, IndexError, ValueError):
            # Meglio una stringa con un segnaposto visibile che un crash
            # dentro un dialogo d'errore.
            logging.warning("Segnaposto non valido nella traduzione: %s", testo[:80])
    return valore


# ---------------------------------------------------------------------------
# Log
# ---------------------------------------------------------------------------
# I messaggi di log sono testo libero, costruito con percorsi, nomi di file e
# numeri: non si possono tradurre per chiave esatta come le etichette. Prima
# si cerca la corrispondenza esatta nel catalogo (per i messaggi fissi), poi
# si prova qualche schema. Gli schemi sono ancorati all'inizio e alla fine,
# così un nome di file non può essere scambiato per un messaggio.
SCHEMI_LOG: tuple[tuple[str, str], ...] = (
    (r"^Cloud (.+): inviato$", "Cloud {0}: sent"),
    (r"^Cloud (.+): saltato$", "Cloud {0}: skipped"),
    (r"^Cloud: errore di invio \((.*)\)$", "Cloud: send error ({0})"),
    (r"^Saltato \(esiste\): (.+)$", "Skipped (exists): {0}"),
    (r"^Smart Batch: correzioni per-file applicate a (\d+) file\.$",
     "Smart Batch: per-file corrections applied to {0} files."),
    (r"^Smart Batch: uso il piano per-file su (\d+) file\.$",
     "Smart Batch: using the per-file plan for {0} files."),
    (r"^Elaborazione parallela: (\d+) processi \(profilo (.+), (\d+) core fisici / (\d+) logici\)\.$",
     "Parallel processing: {0} processes (profile {1}, {2} physical cores / {3} logical)."),
    (r"^Elaborazione parallela: (\d+) thread \(profilo (.+), (\d+) core fisici / (\d+) logici\)\.$",
     "Parallel processing: {0} threads (profile {1}, {2} physical cores / {3} logical)."),
    (r"^ERRORE su (.+?): (.*)$", "ERROR on {0}: {1}"),
    (r"^OK: (.+)$", "OK: {0}"),
    (r"^Batch avviato: (\d+) file -> (.+)$", "Batch started: {0} files -> {1}"),
    (r"^Sorgente: (.+)$", "Source: {0}"),
    (r"^Destinazione: (.+)$", "Destination: {0}"),
    (r"^Selezionati (\d+) file\.$", "Selected {0} files."),
    (r"^Anteprima non disponibile: (.*)$", "Preview unavailable: {0}"),
    (r"^Avvio sviluppo: (.+)$", "Development start: {0}"),
    (r"^Ridimensionato a (\d+)x(\d+) px$", "Resized to {0}x{1} px"),
    (r"^Salvato: (.+)$", "Saved: {0}"),
    (r"^Preset XMP importato: (.+) \((\d+) voci\)$",
     "XMP preset imported: {0} ({1} entries)"),
    (r"^Preset importati: (.+)$", "Presets imported: {0}"),
    (r"^Preset applicato: (.+)$", "Preset applied: {0}"),
    (r"^Preset salvato: (.+)$", "Preset saved: {0}"),
    (r"^Preset esportato: (.+)$", "Preset exported: {0}"),
    (r"^Preset eliminato: (.+)$", "Preset deleted: {0}"),
    (r"^LUT selezionata: (.+)$", "LUT selected: {0}"),
    (r"^Configurazione salvata: (.+)$", "Configuration saved: {0}"),
    (r"^Configurazione caricata: (.+)$", "Configuration loaded: {0}"),
    (r"^Log salvato in (.+)$", "Log saved to {0}"),
    (r"^Logo caricato: (.+)$", "Logo loaded: {0}"),
    (r"^Hot-folder Wi-Fi: (.+)$", "Wi-Fi hot folder: {0}"),
    (r"^Wi-Fi FTP non avviato: (.*)$", "Wi-Fi FTP not started: {0}"),
    (r"^Profilo prestazioni: (.+)\. Denoise e nitidezza aggiornati; il numero di processi resta adattivo\.$",
     "Performance profile: {0}. Denoise and sharpening updated; the number of processes stays adaptive."),
    (r"^Processi: (\d+) scelti a mano\.$", "Processes: {0} chosen manually."),
    (r"^Benchmark completato\. (.*)$", "Benchmark completed. {0}"),
    (r"^Benchmark non riuscito: (.*)$", "Benchmark failed: {0}"),
    (r"^Benchmark: (.+) elaborato in ([\d.]+)s \((.+)\)$",
     "Benchmark: {0} processed in {1}s ({2})"),
    (r"^Monitoraggio cartella attivo su (.+)\. Output: (.+)$",
     "Folder monitoring on {0}. Output: {1}"),
    (r"^Sony: connessione fallita - (.*)$", "Sony: connection failed - {0}"),
    (r"^Sony: (\d+) file ricevuti in (.+)$", "Sony: {0} files received in {1}"),
    (r"^Sony: scatto non riuscito - (.*)$", "Sony: shot failed - {0}"),
)

_schemi_log_compilati = None


def traduci_log(messaggio: str) -> str:
    """Traduce una riga di log per la lingua attiva.

    Usa il catalogo per i messaggi fissi e ``SCHEMI_LOG`` per quelli che
    contengono percorsi e numeri. Se non riconosce il messaggio lo lascia
    com'è: meglio una riga in italiano che una riga vuota.
    """
    global _schemi_log_compilati

    testo = str(messaggio)
    if _lingua == "it":
        return testo
    esatto = CATALOGO_EN.get(testo)
    if esatto is not None:
        return esatto
    if _schemi_log_compilati is None:
        _schemi_log_compilati = tuple(
            (re.compile(schema), tradotto) for schema, tradotto in SCHEMI_LOG
        )
    for schema, tradotto in _schemi_log_compilati:
        trovato = schema.match(testo)
        if trovato:
            try:
                return tradotto.format(*trovato.groups())
            except (IndexError, KeyError):
                return testo
    return testo
