# Changelog

## Unreleased

## 2.0.0 - 2026-12-03

First release of the combined workbench.

- **One file, two tools.** A top bar with **STIG Checklists** and **ACAS Scans** tabs. Each tool runs unchanged in its own frame, so the two can't interfere with each other's styles or scripts.
  - STIG Comment Writer v1.3.5 and ACAS Report Reader v1.2.1, with all their features.
  - A tool loads the first time you open its tab and keeps its work while you switch.
  - The workbench reopens on the last tab you used.
  - The browser tab title follows the tool you're on.
- File pickers, folder access with save-back, browser storage, drag and drop, and PDF printing work the same as in the standalone tools. Saved settings use the same storage keys, so settings saved by the standalone tools in the same browser can carry over.
- `build.py` builds the single file from `src/` (Python 3, standard library only).
