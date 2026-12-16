# The Redactor

Black out what shouldn't be shared. The Redactor finds names, places, organisations, emails, phone numbers, SSNs, card and account numbers in PDF and Word files, lets you decide what goes, and saves a clean copy. Everything runs on your own computer: documents are never uploaded.

Free and open source under the [MIT licence](LICENSE). No account, no licence key, no subscription.

![Reviewing a contract: approved items show as black bars, kept items are underlined](docs/review.png)

## Get it

**Windows app (no Python needed):** download `Redactor-windows-x64.zip` from the [latest release](https://github.com/m-umer-mustafa/redactor/releases/latest), unzip it anywhere and open `Redactor.exe`. The first file takes a few seconds while the language model loads.

**From source (Windows, macOS, Linux):** you need [Python 3.10, 3.11 or 3.12](https://www.python.org/downloads/).

```
git clone https://github.com/m-umer-mustafa/redactor.git
cd redactor
run.bat        # Windows: or just double-click it
./run.sh       # macOS / Linux
```

The first run creates a `.venv`, installs the packages, downloads spaCy's `en_core_web_lg` model (about 600 MB, once) and puts sample documents in `demo_data/`. After that the same command just starts the app, and nothing needs the internet.

## How it works

1. **Drop files in.** PDFs and .docx files, as many as you like. Each is read in the background.
2. **Review.** The document opens as a page. Everything that will be removed shows as a black bar; untick an item in the list to keep it. Select any text the model missed and right-click to black it out too.
3. **Save the clean copy.** PDFs get permanent redaction (the text is removed, not covered); Word files have each item replaced with a label such as `[PERSON]` or `[REDACTED]`. Every save is written to a local audit log: who reviewed it, what was removed and what was kept.

Settings let you choose which kinds of information to look for, how sure the model must be, words that should never be removed, the replacement style and the file-name suffix.

## Project layout

| File | What it does |
| --- | --- |
| `main.py` | App window, pages and the batch / review / save flow |
| `theme.py` | The whole look: colours, type and the Qt stylesheet |
| `ui_components.py` | Drop zone, toasts, the walkthrough overlay |
| `worker.py` | Background reading and saving so the window stays responsive |
| `document_parsers.py` | Text extraction from PDF and DOCX |
| `ml_engine.py` | Microsoft Presidio + spaCy with custom recognisers (IBAN, SWIFT, addresses, amounts and more) |
| `redactor.py` | Applies the approved redactions to PDF or DOCX |
| `audit.py` | The local JSON audit log |
| `build.py` | Builds the Windows app with PyInstaller (`python build.py`, output in `dist/Redactor`) |

Your settings and audit log live in `%APPDATA%\Redactor` on Windows (`~/Library/Application Support/Redactor` on macOS, `~/.local/share/Redactor` on Linux).

## Privacy

Documents are processed locally and never leave your computer. The app sends a few anonymous usage events (app opened, file type added, file saved, counts and settings only, never any document content) so the project can see what people use. Set the environment variable `REDACTOR_NO_ANALYTICS=1` to turn them off.

## Contributing

Issues and pull requests are welcome. To try a change, run the app from source with `run.bat` / `run.sh`; `python test_core.py` runs a quick stress check of the engine. Pushing a tag such as `v2.0.1` makes GitHub Actions build the Windows app and attach `Redactor-windows-x64.zip` to that release (`.github/workflows/release.yml`).

## Licence

[MIT](LICENSE) © 2026 Muhammad Omer Mustafa