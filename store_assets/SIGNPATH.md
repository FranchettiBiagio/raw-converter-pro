# SignPath Foundation — stato della domanda

## Invio

| | |
| --- | --- |
| Data invio | 22 novembre 2026 |
| Modulo | https://signpath.org/apply (HubSpot) |
| Esito | «Form submitted — Thank you, we'll be in touch soon.» |
| Email di contatto | reportage@libero.it |
| Nome utente richiesto | Biagio Franchetti |
| Progetto | Franchetti Raw Converter Pro |
| Repository | https://github.com/FranchettiBiagio/raw-converter-pro |
| Homepage inviata | https://franchettibiagio.github.io/franchetti-raw-converter-site/ |
| Download inviato | https://franchettibiagio.github.io/franchetti-raw-converter-site/#scarica |
| Privacy inviata | https://github.com/FranchettiBiagio/raw-converter-pro/blob/main/PRIVACY.md |
| Licenza | MIT (`LICENSE`), componenti in `THIRD_PARTY_LICENSES.md` |

Copia dei valori inviati: `C:\Users\Administrator\Downloads\signpath_modulo.md`.

## Esito

**Non accolta**, 23 novembre 2026. Motivo dichiarato: il programma è pensato
per progetti che hanno già un livello di fiducia e visibilità pubblica
(stelle, fork, contributori, articoli esterni, discussioni indipendenti,
supporto istituzionale, attività costante). Nessun giudizio sulla qualità.

Invito esplicito a ripresentare la candidatura quando il progetto avrà più
riconoscimento. Alternativa proposta: abbonamento SignPath a pagamento.

Conseguenza immediata: la menzione «certificato di SignPath Foundation» è
stata **rimossa dal sito**, perché non più vera. Il workflow, la politica e
tutto il resto restano: pronti per il giorno in cui la firma sarà possibile.

### Secondo esito — 30 novembre 2026

Risposta di Filippo Deng all'email di integrazione del 23 novembre (thread
Juza, Sergio Pedone, valutazioni Store, TrackingID Microsoft). Testo, in
sintesi: *«non riscontriamo ancora una reputazione pubblica e un
riconoscimento indipendente sufficienti… continuate a rafforzare la presenza
pubblica, in particolare attraverso articoli indipendenti, recensioni,
discussioni nella comunità e una più ampia diffusione… sarete i benvenuti a
ripresentare la candidatura tra qualche settimana o mese»*.

Nessun elemento nuovo contestato: la risposta ripete la prima, con le stesse
parole d'ordine. Le tre informazioni aggiuntive non hanno spostato la
valutazione, quindi **non vanno ripetute** in una terza email.

Conseguenze operative:

- nessuna nuova candidatura prima di aver cambiato **almeno due** indicatori
  della tabella qui sotto (in particolare: articoli indipendenti e
  installazioni, che sono quelli nominati esplicitamente);
- nessun sollecito e nessuna email di cortesia: la pratica è chiusa, e una
  risposta di ringraziamento non aggiunge nulla;
- la prossima candidatura va scritta **in inglese**, con un solo registro e
  senza rimandi a numeri che non siano verificabili da terzi.

## Per ripresentare la candidatura

Obiettivi misurabili, da raggiungere prima di un nuovo invio:

| Indicatore | Adesso | Obiettivo minimo |
| --- | --- | --- |
| Stelle GitHub | 0 | 25-50 |
| Contributori con commit | 1 | 3 (Sergio Pedone è il primo candidato) |
| Fork | 0 | 5 |
| Articoli o video indipendenti | 0 | 1-2 |
| Installazioni Store | 19 in 23 giorni (24/10-15/11/2026) | 1.000+ |
| Valutazioni Store | 4, media 5 (13-18/10/2026) | 25+ |
| README in inglese | no | sì (oggi è solo in italiano) |

### Base di partenza misurata (Partner Center, 24/10-15/11/2026)

| Dato | Valore |
| --- | --- |
| Visualizzazioni pagina scheda | 34 (12 giorni con attività) |
| Tentativi di installazione | 21 |
| Installazioni riuscite | 19 (18 Italia, 1 Cina) |
| Primi avvii | 15 |
| Conversione visita → installazione | 55,9% |
| Scarichi GitHub (release, totale) | 205 |
| Stelle / fork | 0 / 0 |
| SourceForge | 0 download/settimana (non citare) |

Le 4 valutazioni risultano in Partner Center come `revised rating`, con
`original rating` a 0: è la spiegazione più probabile del perché la pagina
pubblica mostra `ratingCount: 0`. Segnalazione a Microsoft: TrackingID
`2610170050000596` («Store Reviews Not Displaying Despite Being Visible in
Partner Center»).

Azioni che portano lì, in ordine di efficacia:

1. **README in inglese** e pagina di presentazione in inglese: senza questo la
   community internazionale non può nemmeno valutare il progetto.
2. **Sergio Pedone come collaboratore**: ha già costruito e testato la versione
   Linux. Un suo pull request reale (guida di build, script di diagnosi, report
   dei test) crea contributore, fork e revisione: esattamente i segnali che
   SignPath chiede.
3. **Una recensione indipendente**: un video YouTube o un articolo di un blog
   di fotografia valgono più di cento stelle comprate.
4. **Pubblicazione sulle community giuste**: forum Juza, r/postprocessing,
   r/opensource, Hacker News «Show HN», Product Hunt, alternativeto.net.
5. **Recensioni sullo Store**: invitare gli utenti soddisfatti, senza incentivi
   (vietati dalla policy Microsoft).

Riapplicare non prima di 3-6 mesi (quindi **non prima di fine febbraio 2027**),
e solo con i numeri sopra raggiunti. Un invio con gli stessi numeri del
30 novembre otterrebbe la stessa risposta: la seconda email lo ha già
dimostrato.

## Cosa non toccare in attesa

SignPath verifica l'origine delle build guardando il repository **nel momento
della firma**. Fino all'approvazione:

- non rinominare il repository e non spostarlo su un'altra organizzazione;
- non cambiare la licenza;
- `.github/workflows/windows-release.yml` deve restare sulla branch `main`;
- non cancellare `CODE_SIGNING_POLICY.md` (è linkato dal modulo e dal sito);
- la frase «Firma gratuita fornita da SignPath.io, certificato di SignPath
  Foundation» deve restare nel footer della pagina di download.

## Dopo l'approvazione: configurazione (circa 30 minuti)

1. **Account SignPath** con accesso GitHub, MFA attiva.
2. **Organization**: `Franchetti`.
3. **Project**: slug `raw-converter-pro`, collegato a
   `github.com/FranchettiBiagio/raw-converter-pro`.
4. **GitHub App di SignPath**: installata solo su questo repository.
5. **Artifact configuration**: creata dall'interfaccia partendo da una build
   reale («create from build»), non scritta a mano. Deve coprire `*.exe`
   (exe e installer usano lo stesso nome di politica).
   Bozza di riferimento, se serve incollarla:

   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <artifact-configuration xmlns="http://signpath.io/artifact-configuration" version="1">
     <zip-file>
       <pe-file path="*.exe" />
     </zip-file>
   </artifact-configuration>
   ```

   Con restrizioni sui metadati: `product-name` = `Franchetti Raw Converter Pro`,
   `product-version` = `2.58.2.0`.

6. **Signing policy**: slug `release-signing`, tipo Authenticode, con
   approvazione manuale (come richiesto dalle condizioni OSS).
7. **Token API**: creato per l'utente, salvato come secret GitHub
   `SIGNPATH_API_TOKEN`.
8. **Variabili del repository** (Settings → Secrets and variables → Actions →
   Variables):

   | Variabile | Valore |
   | --- | --- |
   | `SIGNPATH_ORGANIZATION_ID` | GUID dell'organizzazione |
   | `SIGNPATH_PROJECT_SLUG` | `raw-converter-pro` |
   | `SIGNPATH_SIGNING_POLICY_SLUG` | `release-signing` |
   | `SIGNPATH_ARTIFACT_CONFIGURATION_SLUG` | slug della configurazione |

9. **Prova**: Actions → *Windows release* → Run workflow. I due passi
   `Firma l'exe (SignPath)` e `Firma l'installer (SignPath)` devono passare da
   *skipped* a *success*.

## Cosa cambia dopo la prima firma

- L'installer firmato è quello da caricare su franchettitv.it e da dare a
  Partner Center come *Package URL* per la 2.58.2 (policy 10.2.9 risolta).
- Sparisce l'avviso SmartScreen sui download dal sito.
- Il tag `v2.58.2` crea la release firmata con `SHA256SUMS.txt` e la politica
  di firma nelle note.

## Se chiedono chiarimenti

Rispondere lo stesso giorno, citando il Product ID se la domanda riguarda lo
Store: `XP9CJZTBCW6VS7`. Le richieste tipiche sono: conferma MFA, chiarimento
sul processo di build, richiesta di un artefatto di prova.

Se rifiutano: restano due strade già valutate — riprovare dopo aver accumulato
uso reale (installazioni Store, recensioni pubbliche), oppure certificato
commerciale. La strada MSIX come prodotto nuovo resta esclusa perché
comporterebbe perdere recensioni, installazioni e link del prodotto attuale.
