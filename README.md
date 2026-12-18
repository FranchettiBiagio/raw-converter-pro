# Franchetti Raw Converter Pro

[![Version](https://img.shields.io/badge/version-2.59.0-blue.svg)](https://github.com/FranchettiBiagio/raw-converter-pro/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11%20%7C%20Linux-lightgrey.svg)](#system-requirements)
[![Code signing](https://img.shields.io/badge/code%20signing-not%20signed%20(SHA--256%20published)-grey.svg)](CODE_SIGNING_POLICY.md)
[![Downloads](https://img.shields.io/badge/downloads-GitHub%20Releases-orange.svg)](https://github.com/FranchettiBiagio/raw-converter-pro/releases)

**English** | [Italiano](README.it.md)

**Franchetti Raw Converter Pro** is a free, open-source RAW converter and batch photo editor for Windows and Linux. It develops NEF, CR2, CR3, ARW, RAF, DNG and 20+ other RAW formats locally, with per-file analysis, highlight-protecting tone, guided denoise, 3D LUTs, portable presets, tethering and a self-contained client gallery. No subscription, no account, no cloud, no telemetry.

Built for photographers who deliver hundreds of files per shoot and do not want to upload a wedding to a server. A lightweight, local-first alternative to Lightroom and Darktable for batch RAW development.

> **Version 2.59.0** adds a complete English interface. The Italian interface remains available and is chosen automatically from the Windows language.

---

## Download & Official Links

| Channel | Link |
| --- | --- |
| **Installer (Windows 10/11 x64)** | [Franchetti_Raw_Converter_Setup_v2.59.0.exe](https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/v2.59.0/Franchetti_Raw_Converter_Setup_v2.59.0.exe) |
| **Portable executable** | [FranchettiRawConverterPro.exe](https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/v2.59.0/FranchettiRawConverterPro.exe) |
| **Linux 2.59.0 (experimental)** | [Franchetti_Raw_Converter_2.59.0_Linux_x86_64.tar.gz](https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/linux-2.59.0/Franchetti_Raw_Converter_2.59.0_Linux_x86_64.tar.gz) |
| **Source code 2.59.0** | [Franchetti_Raw_Converter_Sorgente_2.59.0.zip](https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/v2.59.0/Franchetti_Raw_Converter_Sorgente_2.59.0.zip) |
| **macOS source / assisted launcher** | [Franchetti_Raw_Converter_macOS_sorgente_2.59.0.zip](https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/v2.59.0/Franchetti_Raw_Converter_macOS_sorgente_2.59.0.zip) |
| **Preset pack** | [presets_pack.zip](https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/v2.59.0/presets_pack.zip) |
| **Official website** | <https://franchettibiagio.github.io/franchetti-raw-converter-site/> |
| **Source repository** | <https://github.com/FranchettiBiagio/raw-converter-pro> |
| **All releases** | <https://github.com/FranchettiBiagio/raw-converter-pro/releases> |

The Windows installer is **not code-signed** with a commercial certificate. A SHA-256 hash is published next to every download.

---

## What it does

| | |
| --- | --- |
| **Local RAW development** | Decoding and development on your machine; originals are never modified |
| **27 RAW extensions** | ARW, CR2, CR3, NEF, NRW, RAF, DNG, ORF, RW2, PEF, SRW, X3F, 3FR, FFF, RAW, RWL, DCR, K25, KDC, MOS, MRW, ERF, MEF, IIQ, CAP, BRAW, GPR |
| **Per-file analysis** | Each file is analysed at half resolution: histogram, real sensor clipping, noise and ISO |
| **Highlight-protecting tone** | A C1 (Hermite) shoulder curve compresses highlights without losing the white point |
| **Guided denoise** | Noise is measured on the file, not guessed from a slider |
| **Lanczos-3 before filters** | Resizing before tone and colour work, with atomic output writes |
| **3D LUTs** | `.cube` files, trilinear interpolation and adjustable intensity; 108 Franchetti Arts LUTs included |
| **Portable presets** | `.frcpreset` files that move between machines; XMP import in beta |
| **Before/after** | Full-screen PRIMA/DOPO preview before committing the batch |
| **Wi-Fi FTP ingest** | The camera sends files to the PC over the local network |
| **Client gallery** | A self-contained HTML page where the client ticks the shots they want |
| **Tethering** | Hot-folder monitoring for Canon, Nikon, Fujifilm, Panasonic, OM System and Leica; Sony A7S direct |
| **Watermark and copyright** | Proportional watermark, EXIF/IPTC copyright written into the output |
| **English and Italian UI** | Complete English interface, chosen automatically from the Windows language |

### Nikon NEF compression

Not every `.nef` is the same file, and the difference matters here:

| NEF type | Opens? |
| --- | --- |
| Uncompressed, or lossless compressed | Yes |
| **HE / HE\*** (High Efficiency, lossy) | **No, not in this version** |

HE and HE\* are Nikon's own lossy compression (Z6 III, Z8, Z9, Z50 II, Z5 II and others). The application reads RAW files through `rawpy`, which wraps LibRaw, and no **stable** LibRaw release decodes them. The support exists only in the LibRaw 202611 development snapshot, for four bodies (Z6 III, Z8, Z9, Zf), and `rawpy` builds its stable releases only against stable LibRaw releases.

If your camera writes HE or HE\*, convert those files to standard NEF with Nikon NX Studio first, or set the camera to NEF standard or lossless compressed. Every other NEF opens normally.

### Supported RAW formats

The application accepts **27 RAW extensions** through `rawpy`/LibRaw:

```
.arw .cr2 .cr3 .nef .nrw .raf .dng .orf .rw2 .pef .srw .x3f
.3fr .fff .raw .rwl .dcr .k25 .kdc .mos .mrw .erf .mef .iiq .cap .braw .gpr
```

LibRaw may decode additional legacy formats, but only the extensions above are accepted by the file dialog.

### Output formats

JPEG, PNG, TIFF and WebP. Since version 2.59.0, `0 = original` writes at the full RAW resolution, not at a web preview size.

---

## What it does not do

Said up front, so nobody is surprised:

- It is **not a layered editor**: no masks, brushes or compositing.
- It does **not open Nikon NEF HE / HE\*** (high-efficiency compression). See [Nikon NEF compression](#nikon-nef-compression).
- It does **not manage a library or catalogue**: it works on folders.
- There is **no cloud sync** and no mobile app.
- The **macOS package is source with an assisted launcher**, not a native build tested on Apple hardware. It is not advertised as a macOS release.
- The Windows installer is **not code-signed** with a commercial certificate. Verify the SHA-256 before running it.

---

## System requirements

| | Minimum | Recommended |
| --- | --- | --- |
| OS | Windows 10 1809+ x64 | Windows 11 24H2+ |
| RAM | 2 GB | 8 GB+ |
| Disk | 150 MB free | 1 GB+ (SSD for batches) |
| CPU | any x64 | multi-core |
| Display | 1024×768 | 1920×1080+ |
| Network | only for Wi-Fi FTP and cloud | local LAN |

No .NET Framework, no VC++ redistributables, no administrator rights.

Linux: compiled package 2.59.0, built on Linux Mint 22.3 Xfce x86_64 with glibc 2.39, so it runs on Mint 22.x and Ubuntu 24.04 or newer; it needs glibc 2.39 and does **not** run on Ubuntu 22.04 or Debian 12. The 2.58.2 package was built and tested on Ubuntu 22.04, Debian 12 and Linux Mint 22.3 by **Sergio Pedone**.

---

## Install (Windows)

1. Download `Franchetti_Raw_Converter_Setup_v2.59.0.exe`.
2. Verify the hash:

```powershell
certutil -hashfile "Franchetti_Raw_Converter_Setup_v2.59.0.exe" SHA256
```

Expected SHA-256:

```
e662b65fb60dfe60a99652fff1243503366581ec4cfe0f3b6938d1f2e9432f60
```

3. Run the installer. It is per-user, requires no administrator rights and produces no UAC prompt.
4. Uninstall from Windows Settings; no leftovers.

The portable `FranchettiRawConverterPro.exe` does not need installation.

### Linux (experimental)

```bash
tar xzf Franchetti_Raw_Converter_2.59.0_Linux_x86_64.tar.gz
cd FranchettiRawConverterPro
./FranchettiRawConverterPro
```

The package needs **glibc 2.39**: Linux Mint 22.x or Ubuntu 24.04 and newer. On Ubuntu 22.04 or Debian 12 the executable stops with a glibc error; build from source there, or use the 2.58.2 package. Expected SHA-256:

```
83edcc447a009b9f0fb8dd7b539dbe0f7c61bf75898456f408bd2786090c5998
```

The interface follows the system language: English on an English system, Italian on an Italian one. You can change it later in **ADVANCED → Language / Lingua**; it applies at the next start. The 2.59.0 source also builds the same program with the English interface, including the client gallery page and the log.

### macOS (source / assisted launcher)

The macOS package is a source archive with an assisted launcher. It has **not been tested on real Apple hardware** and is not a native, signed `.app`. See [LINUX_MACOS.md](LINUX_MACOS.md) for the exact procedure and limits.

---

## Build from source

Python 3.12+ and the dependencies in `requirements.txt`.

```bash
python -m pip install -r requirements.txt
python main.py          # run from source
python build_exe.py     # build the Windows executable (PyInstaller)
```

---

## Privacy by design

- No telemetry, no analytics, no crash reporting.
- No account, no login.
- Nothing is uploaded. The Wi-Fi FTP server listens on the local network only.
- Originals are never modified: work happens on copies, and output goes to the folder you choose.
- Settings are stored in `%APPDATA%\FranchettiRawConverterPro\impostazioni.json`; the language choice is the only data written outside the program folder.

---

## Code signing policy

The Windows installer is not signed with a commercial certificate, and this is stated on every download page. Integrity is verified with the published SHA-256. The full policy, including what would change if signing became available, is in [CODE_SIGNING_POLICY.md](CODE_SIGNING_POLICY.md).

---

## Ecosystem & Other Software

| Project | What it does | Platforms | License | Distribution |
| --- | --- | --- | --- | --- |
| **Franchetti Raw Converter Pro** | Free open-source RAW converter and batch photo editor | Windows 10/11, Linux | MIT | [GitHub Releases](https://github.com/FranchettiBiagio/raw-converter-pro/releases) · [website](https://franchettibiagio.github.io/franchetti-raw-converter-site/) |
| **Franchetti QR Photo Pro** | Local QR client gallery: the client selects photos from a phone, the photographer delivers only those | Windows 10/11 | Proprietary | [Microsoft Store](https://apps.microsoft.com/detail/9MVSK4CGZMMK) · [website](https://franchettibiagio.github.io/franchetti-qr-photo-pro/) |
| **Franchetti Lab** | LUT and look suite: build a 3D LUT from a reference photo and apply it to a series | Windows 10/11 | Proprietary freeware | [Microsoft Store](https://apps.microsoft.com/detail/9P7P6ZQK32ZG) · [website](https://franchettibiagio.github.io/franchetti-lab-site/) |
| **Sony Live Composite** | Android remote and live compositor for Sony and Olympus cameras over Wi-Fi | Android | All rights reserved | Not published yet |

---

## Documentation

- [FAQ.md](FAQ.md) — common questions and limits.
- [User Manual (English)](USER_MANUAL.md) — workflow, options, watermark, batch processing and client gallery, written for 2.59.0.
- [Illustrated guide (Italian, HTML)](https://franchettibiagio.github.io/raw-converter-pro/guida_illustrata/guida.html) — every screen explained field by field, with numbered procedures.
- [Illustrated guide (Italian, PDF)](https://franchettibiagio.github.io/raw-converter-pro/guida_illustrata/Guida_Illustrata_2.58.0.pdf) — print-ready A4 version.
- [GUIDA_COMPLETA.md](GUIDA_COMPLETA.md) — complete Italian guide, every function explained.
- [CHANGELOG.md](CHANGELOG.md) — version history.
- [TECHNICAL_SPECS.md](TECHNICAL_SPECS.md) — pipeline and technical details.
- [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) — bundled components.

---

## Press & community

Independent coverage and public discussion, in chronological order:

- **8 October 2026 — JuzaPhoto** (Italian photography forum): public thread, six pages, with user tests and technical criticism — <https://www.juzaphoto.com/topic2.php?l=it&t=5375836>
- **3 December 2026 — JuzaPhoto**: second thread on version 2.59.0, software section, with technical questions and user reports — <https://www.juzaphoto.com/topic2.php?l=it&t=5409354>
- **4 December 2026 — Nikonland**: developer presentation and [software catalogue entry](https://www.nikonland.it/index.php?app=nlsoftware&controller=index&do=view&id=11&module=catalog) updated to 2.59.0 on 8 December 2026 — <https://www.nikonland.it/index.php?/blogs/entry/2777-franchetti-raw-converter-pro-presentazione-dello-sviluppatore/>
- **9 December 2026 — FOTOnow!/FOTO HITS** (Germany): article, also included in its newsletter — <https://www.foto-now.de/news/artikel/kostenloser-raw-konverter-raw-converter-pro-verarbeitet-rohdaten-und-wendet-luts-an/>
- **14 December 2026 — WindowsForum** (English-language): article on 2.59.0, including the stated limitations — <https://windowsforum.com/news/franchetti-raw-converter-pro-2-59-0-free-windows-batch-editor-adds-english-interface-but-check-copyright-settings.456943/>
- **15 December 2026 — Photo Review** (Australia): article on 2.59.0 with the processing pipeline — <https://www.photoreview.com.au/news/products/new-free-raw-file-converter-released/>

FOTOnow!/FOTO HITS is part of fivemonkeys.group, the publisher of CHIP, DigitalPHOTO and fotocommunity.de. No payment was made for the FOTO HITS article, and its text is not a press release reprinted word for word.

---

## License

MIT — see [LICENSE](LICENSE). Third-party components are listed in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

## Author

**Biagio Franchetti** — design, development, documentation.

- GitHub: <https://github.com/FranchettiBiagio>
- Email: `reportage@libero.it`
- Project website: <https://franchettibiagio.github.io/franchetti-raw-converter-site/>

For bug reports, questions, or press requests, open an issue or write to the email above.
