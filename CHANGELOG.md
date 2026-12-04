# Changelog

## Unreleased

## 2.1.0 - 2026-12-03

- **System Summary tab.** One page per system: each host's open STIG findings (CAT I/II/III, not reviewed, % reviewed) next to its open ACAS findings (Critical/High/Medium/Low, overdue), with totals.
  - Uses whatever is open right now: the checklists on the STIG tab and the checked scans on the ACAS tab. Findings marked Done on the ACAS tab are left out.
  - Hosts are matched by short name, NetBIOS name or IP. The page lists hosts that are in the scans with no checklist, and hosts with checklists that aren't in the scans.
  - Download CSV, and Print / Save as PDF with the system name, preparer and marking from the ACAS tab. The marking prints at the top and bottom of every page.
- **Backup and Restore** buttons in the top bar. Backup saves every saved setting from both tools (My info, templates, drafts, Done marks, report details, due-date settings) to one .json file. Restore loads one back after you confirm, replacing the current settings, and reloads the workbench. Checklist and scan files are not part of the backup.
- **Network blocked.** The page now tells the browser to refuse every network request from the workbench and both tools, so nothing can be sent anywhere. File pickers, folder save-back, downloads, browser storage and printing still work. The top bar says "Offline · network blocked".
- Each tool has a small read-only `cwbSummary()` function the summary tab calls to count findings. It doesn't change either tool's behavior.

## 2.0.0 - 2026-12-03

First release of the combined workbench.

- **One file, two tools.** A top bar with **STIG Checklists** and **ACAS Scans** tabs. Each tool runs unchanged in its own frame, so the two can't interfere with each other's styles or scripts.
  - STIG Comment Writer v1.3.5 and ACAS Report Reader v1.2.1, with all their features.
  - A tool loads the first time you open its tab and keeps its work while you switch.
  - The workbench reopens on the last tab you used.
  - The browser tab title follows the tool you're on.
- File pickers, folder access with save-back, browser storage, drag and drop, and PDF printing work the same as in the standalone tools. Saved settings use the same storage keys, so settings saved by the standalone tools in the same browser can carry over.
- `build.py` builds the single file from `src/` (Python 3, standard library only).
