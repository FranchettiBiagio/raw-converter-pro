# Licenze di terze parti

Franchetti Raw Converter Pro è distribuito con licenza MIT (vedi
[LICENSE](LICENSE)). L'eseguibile e l'installer includono i componenti open
source elencati qui sotto, usati senza modifiche.

Tutte le licenze sono approvate dall'Open Source Initiative (OSI): nessun
componente è proprietario e nessuna licenza impone restrizioni commerciali o
doppia licenza al programma.

---

## Componenti inclusi nell'eseguibile Windows

| Componente | Versione | Licenza | Note |
| --- | --- | --- | --- |
| Python | 3.12 | PSF-2.0 | runtime |
| Tcl/Tk (Tkinter) | 8.6 | Tcl/Tk license (BSD-style) | interfaccia grafica |
| rawpy | 0.27.1 | MIT | binding Python per LibRaw |
| LibRaw | inclusa in rawpy | LGPL-2.1 **oppure** CDDL-1.0, a scelta | decodifica RAW, non modificata |
| NumPy | 2.5.3 | BSD-3-Clause | |
| Pillow | 12.3.0 | MIT-CMU (HPND) | |
| scikit-image | 0.26.0 | BSD-3-Clause | |
| SciPy | 1.18.1 | BSD-3-Clause | |
| imageio | 2.38.1 | BSD-2-Clause | |
| tifffile | 2026.10.15 | BSD-3-Clause | |
| lazy-loader | 0.6 | BSD-3-Clause | |
| networkx | 3.7 | BSD-3-Clause | |
| PyWavelets | 1.10.0 | MIT e BSD-3-Clause | |
| customtkinter | 6.0.0 | MIT | |
| darkdetect | 0.8.0 | BSD-3-Clause | |
| watchdog | 6.0.0 | Apache-2.0 | |
| piexif | 1.1.3 | MIT | |
| requests | 2.34.2 | Apache-2.0 | |
| urllib3 | 2.8.0 | MIT | |
| idna | 3.20 | BSD-3-Clause | |
| charset-normalizer | 3.5.1 | MIT | |
| certifi | 2026.7.22 | MPL-2.0 | |
| pyftpdlib | 2.2.0 | MIT | |
| opencv-python-headless | 5.0.0.93 | Apache-2.0 (OpenCV); wrapper MIT | |

### Note su LibRaw (LGPL-2.1)

LibRaw è usata senza modifiche, come libreria dinamica richiamata da rawpy e
inclusa nell'eseguibile. Il codice sorgente di LibRaw è pubblicamente
disponibile su <https://www.libraw.org/download> e
<https://github.com/LibRaw/LibRaw>; il pacchetto sorgente corrispondente alla
versione inclusa è disponibile su richiesta a `reportage@libero.it`.

### Strumenti di build

Questi programmi servono a produrre le release e non fanno parte del codice del
progetto:

| Strumento | Versione | Licenza | Note |
| --- | --- | --- | --- |
| PyInstaller | 6.22.3 | GPL-2.0-or-later con l'eccezione per il bootloader | genera l'eseguibile; l'eccezione consente di distribuire il programma prodotto con qualunque licenza |
| UPX | disponibile | GPL-2.0-or-later con l'eccezione di compressione | comprime l'eseguibile; l'eccezione consente di distribuire l'eseguibile compresso con qualunque licenza |

---

## Third-Party Licenses

This software bundles the following open-source components, unmodified. All
licenses are OSI-approved. Component versions and license identifiers are taken
from the package metadata of the build environment.

### rawpy — MIT License
Copyright (c) 2014 Maik Riechert

### LibRaw — LGPL-2.1 or CDDL-1.0
Copyright (c) 2008-2024 LibRaw LLC. Used unmodified. Source:
https://www.libraw.org/download

### Pillow — MIT-CMU (HPND)
Copyright (c) 1997-2024 Pillow contributors

### NumPy — BSD-3-Clause
Copyright (c) 2005-2024 NumPy Developers

### scikit-image — BSD-3-Clause
Copyright (c) 2009-2022 the scikit-image team

### SciPy — BSD-3-Clause
Copyright (c) 2001-2002 Enthought, Inc.; 2003-2024 SciPy Developers

### imageio — BSD-2-Clause
### tifffile — BSD-3-Clause
### lazy-loader — BSD-3-Clause
### networkx — BSD-3-Clause
### PyWavelets — MIT and BSD-3-Clause
### customtkinter — MIT License
Copyright (c) 2023 Tom Schimansky
### darkdetect — BSD-3-Clause
### watchdog — Apache-2.0
### piexif — MIT License
### requests — Apache-2.0
### urllib3 — MIT License
### idna — BSD-3-Clause
### charset-normalizer — MIT License
### certifi — MPL-2.0
### pyftpdlib — MIT License
Copyright (c) 2007 Giampaolo Rodola'
### opencv-python-headless — Apache-2.0 (OpenCV); wrapper MIT
### Python — PSF-2.0
Copyright (c) 2001-2024 Python Software Foundation
### Tcl/Tk (Tkinter) — Tcl/Tk license (BSD-style)

The full license text of each component is distributed with the corresponding
package (metadata `licenses/` directory on PyPI).

---

## Attribution Requirements

If you distribute this software (modified or unmodified), you must:

1. **Include this LICENSE file** in all distributions
2. **Retain copyright notices** in source code
3. **Provide attribution** in About dialog / documentation:
   > "Franchetti Raw Converter Pro includes software developed by the rawpy/LibRaw, Pillow, NumPy, scikit-image, customtkinter, watchdog, pyftpdlib and OpenCV projects."

Commercial distribution is permitted under MIT terms.
