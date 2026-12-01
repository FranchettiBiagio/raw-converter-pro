# Privacy Policy

**Effective Date**: January 25, 2025  
**Last Updated**: December 1, 2026  
**Version**: 2.59.0

---

## Summary

**Franchetti Raw Converter Pro collects zero personal data.**  
No analytics, no telemetry, no crash reports. By default it makes no network
connections. Your files never leave your computer unless you explicitly enable
**Wi-Fi FTP** (local network only) or **Cloud Dispatch** (Telegram/Dropbox).

---

## Data We Do NOT Collect

| Category | Collected? | Details |
|----------|------------|---------|
| **Personal Identifiable Information** | ❌ No | Name, email, IP, location, device ID |
| **Usage Analytics** | ❌ No | Feature usage, session duration, frequency |
| **File Content** | ❌ No | RAW files, output JPEGs, metadata |
| **File Paths/Names** | ❌ No | Source/destination folders, filenames |
| **System Information** | ❌ No | Hardware specs, OS version, installed software |
| **Error/Crash Data** | ❌ No | Stack traces, exception details |
| **License/Registration** | ❌ No | No activation, no account system |

---

## Data Processing (Local Only)

All processing occurs **entirely on your device**:

1. **File Selection**: You choose files/folders via native OS dialogs
2. **RAW Decoding**: LibRaw processes files in memory
3. **Image Operations**: Pillow resizes, watermarks, encodes JPEG
4. **Output**: Files written to your chosen destination folder
5. **Memory Cleanup**: All data released on app close

**No temporary files** are created outside your output folder, except the
benchmark scratch folder (created under the system temp directory, read-only on
originals, removed afterwards).

---

## Network Activity

| Connection Type | Present? | Purpose |
|-----------------|----------|---------|
| Telemetry/Analytics | ❌ No | — |
| Crash Reporting | ❌ No | — |
| Update Checks | ❌ No | Manual only |
| License Validation | ❌ No | No license system |
| Cloud Sync | ⚠️ Optional | Telegram/Dropbox only when you enable Cloud Dispatch |
| Wi-Fi FTP | ⚠️ Optional | Local LAN inbound server on port 2121; no internet |
| Any Outbound | ⚠️ Optional | Only explicit Cloud Dispatch |

The FTP receiver is an **inbound local-network server**: it accepts uploads from
your camera and never connects to the internet. Cloud Dispatch is off by
default; when enabled, previews are sent only to the channels you configured
(Telegram bot API or Dropbox API). No other outbound traffic exists.

---

## Your Rights (GDPR / CCPA / LGPD)

Since we process **no personal data**, these regulations don't apply. However, you retain full control:

| Right | How to Exercise |
|-------|-----------------|
| **Access** | No data exists to access |
| **Rectification** | No data exists to correct |
| **Erasure** | Delete the executable |
| **Portability** | No data to export |
| **Restriction** | Don't run the app |
| **Objection** | Don't run the app |
| **Automated Decisions** | None performed |

---

## Children's Privacy

The application does not target children under 13 (or 16 in EU). No age verification needed — no data collected from anyone.

---

## Third-Party Services

**None by default.** The application:
- Does not embed web views/browsers
- Does not contact any server on its own
- Does not integrate with social media
- Does not use advertising SDKs
- Does not use analytics platforms (Google Analytics, Mixpanel, etc.)

---

## Bundled Libraries (Local Processing Only)

| Library | Purpose | Data Access |
|---------|---------|-------------|
| **LibRaw** (via rawpy) | RAW file decoding | Reads your selected files only |
| **Pillow** | Image processing | Operates on in-memory images |
| **NumPy** | Array operations | In-memory numerical computation |
| **tkinter** | GUI framework | OS window management only |

These libraries run **locally** within the application process. They have no network capability and no data persistence beyond your explicit file operations.

---

## File System Access

| Location | Access Type | Purpose |
|----------|-------------|---------|
| Source RAW files | Read-only | User-selected via dialog |
| Output folder | Write | User-selected via dialog |
| Application folder | Read-only | Executable and bundled resources |
| Temp (%TEMP%) | Write | Benchmark scratch folder, removed afterwards |
| AppData (`%APPDATA%\FranchettiRawConverterPro`) | Write | Log file and one settings file (language only) |
| Registry | None | Not used |

The settings file is `impostazioni.json` and contains a single key, `lingua`
(`it` or `en`). It exists so the program can reopen in the language you chose.
Delete it and the program returns to the Windows language. It contains no file
paths, no file names, no credentials and no history.

---

## Data Retention

| Data | Retention |
|------|-----------|
| In-memory image data | Released immediately after each conversion |
| Log messages (GUI) | Session only, cleared on close |
| Log file (`franchetti_log.txt`) | Kept in the app data folder until you delete it |
| Language preference | Kept until you change it or delete `impostazioni.json` |
| Output JPEGs | Forever (your files, your control) |

---

## Cookies / Local Storage

**Not applicable** — This is a native desktop application, not a web application. No cookies, localStorage, sessionStorage, IndexedDB, or similar technologies are used.

---

## International Data Transfers

**None** — No data leaves your device, so no cross-border transfers occur.

---

## Security Measures

| Measure | Implementation |
|---------|----------------|
| Encryption at rest | Your OS (BitLocker, FileVault, LUKS) |
| Encryption in transit | N/A (no transit) |
| Access control | OS file permissions |
| Audit logging | N/A (no server) |
| Data minimization | Zero collection by design |

---

## Changes to This Policy

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2024-09-18 | Initial policy |

Future changes will be posted here and in the application's About dialog. Material changes will be highlighted.

---

## Contact

**Data Protection Officer**: `privacy@franchetti.dev`  
**General Contact**: `support@franchetti.dev`  
**Postal**: Franchetti, [Address], Italy

---

## Legal Basis (GDPR Art. 6)

No processing occurs → no legal basis required.  
If you consider file conversion "processing," the basis is **Article 6(1)(b)**: necessary for the performance of a contract (the software license) at your explicit direction.

---

## Compliance

| Regulation | Status | Notes |
|------------|--------|-------|
| **GDPR (EU 2016/679)** | ✅ Compliant | No personal data processed |
| **CCPA (California)** | ✅ Compliant | No personal information collected |
| **LGPD (Brazil)** | ✅ Compliant | No dados pessoais processados |
| **PIPEDA (Canada)** | ✅ Compliant | No personal information collected |
| **PDPA (Singapore)** | ✅ Compliant | No personal data collected |
| **POPIA (South Africa)** | ✅ Compliant | No personal information processed |

---

## Verification

You can verify our claims:

1. **Network Monitor**: Run Wireshark/Process Monitor — no connections unless you enable Cloud Dispatch or Wi-Fi FTP
2. **File Monitor**: Run ProcMon — reads your input, writes your output (plus the temporary benchmark folder, removed afterwards)
3. **Registry Monitor**: No keys created/read
4. **Source Code**: Full source available on GitHub for audit
5. **Binary Analysis**: Network code (`requests`) is present only for explicit Cloud Dispatch; no telemetry or update endpoints

---

*This policy reflects the actual behavior of Franchetti Raw Converter Pro v2.59.0. If you observe any discrepancy, please contact privacy@franchetti.dev immediately.*