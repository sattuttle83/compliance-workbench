# Compliance Workbench

One offline HTML file that combines the **STIG Comment Writer** and the **ACAS Report Reader**. It runs fully offline, so it can be carried into an air-gapped environment.

## Use it
1. Download `compliance-workbench-v2.0.0.html` (the version is in the file name), copy it to the machine, and open it in Edge or Chrome.
2. Use the tabs at the top to switch tools:
   - **STIG Checklists**: the STIG Comment Writer (v1.3.5). Open checklists, evaluate rules and write comments from your templates.
   - **ACAS Scans**: the ACAS Report Reader (v1.2.1). Load scan .zip, .nessus or .csv files and work the Fix Plan.

Each tool keeps its work while you switch tabs, and the workbench reopens on the last tab you used. Your saved settings (My info, templates, done checkmarks, SLA settings) are stored in the browser the same way as in the standalone tools.

## How it's built
Each tool runs in its own frame inside the workbench page, so their styles, element IDs and script names can't clash. The frames stay on the page's own origin, so file pickers, folder access, browser storage and printing work the same as in the standalone tools.

```
src/shell.html                       the tab bar and frame host
src/modules/stig-comment-writer.html STIG Comment Writer source
src/modules/acas-report-reader.html  ACAS Report Reader source
VERSION                              current version, e.g. 2.0.0
build.py                             builds the single file
compliance-workbench-v<VERSION>.html the built file (committed, this is what you download)
```

Edit the files under `src/`, never the built file. Then build:

```
python3 build.py
```

It needs Python 3 and nothing else.

## Versions
See [CHANGELOG.md](CHANGELOG.md). The version is in the file name and shows in the workbench's top bar.

To release a new version:
1. Make the change under `src/` and add it under **Unreleased** in `CHANGELOG.md`.
2. Update `VERSION`, and rename **Unreleased** to the new version and date.
3. Run `python3 build.py`. It removes the old built file and writes the new one. Update the file name in this README.
4. Commit, then tag: `git tag -a v2.0.1 -m "v2.0.1"` and `git push --follow-tags`.

## Where it came from
- STIG Comment Writer: [sattuttle83/stig-comment-writer](https://github.com/sattuttle83/stig-comment-writer), v1.3.5
- ACAS Report Reader: [sattuttle83/acas-report-reader](https://github.com/sattuttle83/acas-report-reader), v1.2.1

Their history stays in those repos.
