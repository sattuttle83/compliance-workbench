# Compliance Workbench

One offline HTML file that combines the **STIG Comment Writer** and the **ACAS Report Reader**. It runs fully offline, so it can be carried into an air-gapped environment.

## Use it
1. Download `compliance-workbench-v2.6.0.html` (the version is in the file name), copy it to the machine, and open it in Edge or Chrome.
2. Use the tabs at the top to switch tools:
   - **STIG Checklists**: the STIG Comment Writer (v1.3.9). Open checklists, evaluate rules, write comments from your templates, and see or reuse each checklist's current comment.
   - **ACAS Scans**: the ACAS Report Reader (v1.3.1). Load scan .zip, .nessus or .csv files, work the Fix Plan, set statuses (POA&M, risk accepted, false positive), check Scan health, and print reports or an eMASS POA&M CSV from the Reports and Export tabs.
   - **System Summary**: each host's open STIG findings next to its open ACAS findings, from whatever is open in the other two tabs. Click a host or a number to jump to it in the STIG or ACAS tab. Download it as CSV or print it to PDF. It also lists hosts that are scanned but have no checklist, and the reverse.
3. Click **Save** in the top bar once and pick where your save file goes. It is the one place to save: it holds your settings and tracking from both tools (My info, templates, drafts, Done marks, statuses and notes, report details, due dates) in one .json file, and from then on it **autosaves** to that file every time you change something, such as an ACAS remediation checkbox. The top bar shows the file and when it last saved; if it says **Autosave paused**, click **Resume**. **Restore** loads a save file back, for example after a browser reset or on another machine. Restore also takes an older ACAS session file or STIG profile export. Checklists stay in their .ckl/.cklb files and scans in their zips.

Each tool keeps its work while you switch tabs, and the workbench reopens on the last tab you used. Next time you open it, click **Reopen last session** to bring back your checklists and scans in one click.

Your name and team are shared: STIG My info's name and team and the ACAS tab's Prepared by and Office/Org stay the same.

The page blocks all network access (a Content-Security-Policy in the page), so nothing can be sent anywhere, even by mistake. Your saved settings (My info, templates, done checkmarks, SLA settings) are stored in the browser the same way as in the standalone tools.

## How it's built
Each tool runs in its own frame inside the workbench page, so their styles, element IDs and script names can't clash. The frames stay on the page's own origin, so file pickers, folder access, browser storage and printing work the same as in the standalone tools. Each tool's source has a few additions at the end of its script: `cwbSummary()` (counts for the System Summary), `cwbOpenList()` / `cwbReopen()` (Reopen last session), `cwbFocus()` (summary click-through) and `cwbIdentity()` (shared name and team). They only call the tool's own functions.

```
src/shell.html                       the tab bar, frame host, System Summary, Save/Restore
src/modules/stig-comment-writer.html STIG Comment Writer source
src/modules/acas-report-reader.html  ACAS Report Reader source
VERSION                              current version, e.g. 2.6.0
build.py                             builds the single file
compliance-workbench-v<VERSION>.html the built file (committed, this is what you download)
```

Edit the files under `src/`, never the built file. To bring in a new release of either tool, copy its built .html over the module file, then add the workbench hooks (`cwbSummary` and the others) back at the end of its script; copy them from the current module. Then build:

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
- STIG Comment Writer: [sattuttle83/stig-comment-writer](https://github.com/sattuttle83/stig-comment-writer), v1.3.9
- ACAS Report Reader: [sattuttle83/acas-report-reader](https://github.com/sattuttle83/acas-report-reader), v1.3.1

Their history stays in those repos.
