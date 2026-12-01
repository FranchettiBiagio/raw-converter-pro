# Franchetti Raw Converter Pro 2.59.0

A free, open-source (MIT) RAW and JPEG converter for Windows, written by a
photographer. Everything runs on your machine: no account, no telemetry, no
cloud, no subscription.

**Website:** <https://franchettibiagio.github.io/franchetti-raw-converter-site/>
**Download (Windows):** <https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/v2.59.0/Franchetti_Raw_Converter_Setup_v2.59.0.exe>
**Download (portable):** <https://github.com/FranchettiBiagio/raw-converter-pro/releases/download/v2.59.0/FranchettiRawConverterPro.exe>
**Download (Linux, experimental, 2.58.2 build):** <https://www.franchettitv.it/downloads/Franchetti_Raw_Converter_2.58.2_Linux_x86_64.tar.gz>

*Italiano: [README.md](README.md)*

---

## Why it exists

Converting a shoot should not require a monthly subscription, and it should not
require uploading someone's wedding to a server. This program does one job:
take a folder of RAW files, apply a tone curve that does not blow the
highlights, and give you JPEGs.

It is a one-person project. There is no company behind it.

## What it does

| | |
| --- | --- |
| **Local RAW development** | Decoding and development on your machine, originals never modified |
| **Highlight-protecting tone** | The curve is built to keep highlights from clipping |
| **Guided denoise** | Noise is measured on the file, not guessed from a slider |
| **3D LUTs** | `.cube` files, plus bundled looks |
| **Portable presets** | `.frcpreset` files that move between machines; XMP import in beta |
| **Smart Batch** | Each file analysed at half resolution: histogram, real sensor clipping, noise |
| **Before/after** | Full-screen PRIMA/DOPO preview before committing |
| **Wi-Fi FTP** | The camera sends to the PC over the local network |
| **Client gallery** | A self-contained page where the client ticks the shots they want |
| **Tethering** | Hot-folder monitoring for Canon, Nikon, Fujifilm, Panasonic, OM System, Leica; Sony A7S direct |
| **Watermark and copyright** | Proportional watermark, EXIF/IPTC copyright written into the output |
| **English interface** | Complete English UI, chosen automatically from the Windows language and switchable in Advanced → Language |

### Supported RAW formats

Sony (ARW, SRF, SR2), Canon (CR2, CR3, CRW), Nikon (NEF, NRW), Fujifilm (RAF),
Olympus/OM System (ORF), Panasonic (RW2, RAW), DNG, and PEF, SRW, X3F, 3FR,
FFF, RWL, DCR, K25, KDC, MOS, MRW — 25+ extensions via rawpy/LibRaw 0.21+
(AHD for Bayer sensors, AAHD for Fujifilm X-Trans).

## What it does not do

Said up front, so nobody is surprised:

- It is **not a layered editor**: no masks, brushes or compositing.
- It does **not manage a library or catalogue**: it works on folders.
- There is **no cloud sync** and no mobile app.
- The interface is available in **English and Italian**: the first start follows
  the Windows language, and you can change it in *Advanced → Language*. The
  choice is remembered at the next start.
- The **macOS build has never been tested on real Apple hardware** and is
  therefore not advertised.
- The Windows installer is **not code-signed** with a commercial certificate.
  A SHA-256 hash is published next to every download.

## Download and install

| | |
| --- | --- |
| Installer | 102.123.706 bytes |
| SHA-256 | `e662b65fb60dfe60a99652fff1243503366581ec4cfe0f3b6938d1f2e9432f60` |
| Install | per-user, no administrator rights, no UAC prompt |
| Uninstall | Windows Settings, no leftovers |

Verify the file before running it:

```
certutil -hashfile "Franchetti_Raw_Converter_Setup_v2.59.0.exe" SHA256
```

### Linux (experimental)

The compiled Linux package is still **2.58.2**; the 2.59.0 source in
`Franchetti_Raw_Converter_Sorgente_2.59.0.zip` builds the same program with the
English interface.

```
tar xzf Franchetti_Raw_Converter_2.58.2_Linux_x86_64.tar.gz
./FranchettiRawConverterPro
```

Built on Ubuntu 22.04 LTS to stay on **glibc 2.35**, so it also runs on Debian 12
and Linux Mint 22.x. Tk is bundled, so there is no "tkinter missing" problem.
Tested on Ubuntu 22.04, Debian 12 and Mint 22.3 by **Sergio Pedone**.

| | |
| --- | --- |
| Archive | 149.647.813 bytes |
| SHA-256 | `eff9af465847ce42eed892e16405b0e27712cc7bd98d8cff4e913ccfa312ae9e` |

## System requirements

| | Minimum | Recommended |
| --- | --- | --- |
| OS | Windows 10 1809+ x64 | Windows 11 24H2+ |
| RAM | 2 GB | 8 GB+ |
| Disk | 150 MB free | 1 GB+ (SSD for batches) |
| CPU | any x64 | multi-core |
| Display | 1024×768 | 1920×1080+ |
| Network | only for Wi-Fi FTP and cloud | local LAN |

No .NET Framework, no VC++ redistributables, no admin rights.

## Privacy by design

- No telemetry, no analytics, no crash reporting.
- No account, no login.
- Nothing is uploaded. The Wi-Fi FTP server listens on the local network only.
- Originals are never modified: work happens on copies, and output goes to the
  folder you choose.

## Building from source

Python 3.12+ and the dependencies in `requirements.txt`.

```bash
python -m pip install -r requirements.txt
python main.py          # run from source
python build_exe.py     # build the Windows executable (PyInstaller)
```

## Code signing policy

The Windows installer is not signed with a commercial certificate, and this is
stated on every download page. Integrity is verified with the published
SHA-256. The full policy, including what would change if signing became
available, is in [CODE_SIGNING_POLICY.md](CODE_SIGNING_POLICY.md).

## License

MIT — see [LICENSE](LICENSE). Third-party components are listed in
[THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

## Credits

- **Biagio Franchetti** — design, development, documentation.
- **Sergio Pedone** — Linux builds and testing: Ubuntu 22.04 LTS, Debian 12,
  Linux Mint 22.3.

## Contact

`reportage@libero.it` — for bug reports, questions, or if you write about
software and want material for an article.
