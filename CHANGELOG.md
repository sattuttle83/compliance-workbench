# Changelog

## Unreleased

## 2.6.0 - 2026-12-04

- **Reopen last session in one click.** The workbench remembers what you had open, and the next visit shows a bar: "Pick up where you left off: 12 checklists from *folder* and 3 ACAS scan files". **Reopen last session** brings it all back:
  - **STIG:** the checklist folder you opened and the checklists you picked from it. Edge asks once to allow access to the folder, and auto-save to the checklists keeps working. Checklists opened with **Open files** come back too.
  - **ACAS:** the scan files you loaded and which scans were checked. Copies of the scan files are kept in this browser, so no permission is needed.
  - **Not now** hides the bar. **Forget** deletes the remembered folder and the copies of your scan files.
- **Click through from the System Summary.**
  - A host name or a STIG number opens the STIG tab filtered to that host's rules: CAT I/II/III open the Open rules of that CAT, and Not reviewed opens the Not Reviewed rules. A "Showing host DC01 · Show all hosts" chip shows the filter.
  - An ACAS number opens that host's worksheet on the ACAS Hosts tab.
- **Enter your name and team once.** STIG My info **name** and **team** and the ACAS tab's **Prepared by** and **Office/Org** stay the same, both ways, as you type. Comments and report PDFs pick up the change.
- **ACAS Report Reader updated to v1.3.1.** The colored Scan summary by file report from 2.2.1 is now part of the standalone ACAS Report Reader too, so it won't be lost when ACAS is next updated.
- **Autosave never waits more than about half a second** after a change, even when several changes come in a row. Before, each new change restarted the wait.
- Each tool has a few more small workbench hooks at the end of its script (`cwbOpenList`, `cwbReopen`, `cwbFocus`, `cwbIdentity`), next to `cwbSummary`. They only call the tool's own functions.

## 2.5.0 - 2026-12-04

- **The save file autosaves.** The first time you click **Save**, you pick where the .json file goes. From then on the workbench rewrites that file every time something changes, within about half a second. That covers:
  - each ACAS remediation checkbox (fix-level and host-level), status, note, ticket and milestone
  - report details and due dates
  - STIG My info, templates and drafts
- **Status in the top bar:**
  - "Autosaving to *file* · saved *time*", with **Change** to pick a different file
  - "Autosave off" until you pick a file
  - **Autosave paused** with **Resume**, when Edge needs your OK again to edit the file (for example after the browser restarts). Changes made while paused stay in the browser and are written when you click Resume.
  - **Autosave failed** with the reason and **Retry** / **Change file**, for example a file that was moved, is locked or sits on a share the browser can't write to
- The workbench remembers the file between visits, so autosave picks up again when you reopen it.
- **Restore** opens a file dialog. Restoring a workbench save file also makes that file the autosave file, so there is one place to save and restore.
- This works through the browser's "storage changed" event, so the tool files aren't changed. Browsers without file access (Firefox) still download a save file when you click Save.

## 2.4.0 - 2026-12-04

- **One place to save and restore.** The top bar's **Save** button (was Backup) saves the settings and tracking from both tools to one .json file:
  - My info, templates and unfinished drafts
  - ACAS Done marks, statuses, notes, tickets and milestones
  - report details and due-date settings

  **Restore** loads it back. Checklists stay in their .ckl/.cklb files and scans in their zips, as before.
- **The tools' own save buttons are hidden inside the workbench.** That's the ACAS "Session file" section on its Settings tab, and STIG's Export profile / Import profile in My info. The standalone tools still have them, and the tool files aren't changed: the workbench hides them with a style when each tool loads.
- **Restore also takes the older files**, so nothing saved before is stranded:
  - an ACAS session file (replaces only the ACAS tracking and settings)
  - a STIG profile export (replaces only My info)
  - backup files from 2.1.0 to 2.3.0
- Save files are now named `compliance-workbench-save-YYYY-MM-DD.json`.

## 2.3.0 - 2026-12-04

- **STIG Comment Writer updated to v1.3.9** (was v1.3.5), with everything in its 1.3.8 and 1.3.9 releases:
  - a **Current comments** panel beside the comment box, for viewing, copying, editing or loading any checklist's existing comment into the template
  - **Export profile / Import profile** in My info
  - a collapsible "Checklists with this rule" table that scrolls when there are many checklists
  - stable section numbers
  - auto-save asks for edit permission again instead of failing, and a **Fix** button explains any save failure (lost permission, file locked in STIG Viewer, read-only, moved, drive full, network or USB drive) with Retry, Allow editing again or Download copies
- Backup and Restore already cover the new saved setting (`scw.targetsCollapsed`).
- ACAS Report Reader is unchanged (v1.3.0 with the colored Scan summary by file report from 2.2.1).

## 2.2.1 - 2026-12-04

- **Scan summary by file report has color**, like the other ACAS reports:
  - severity column headers and counts are colored severity labels
  - CAT I and Overdue numbers in the top boxes are colored when not zero
  - overdue counts and login problems are red, and closed % is green when above zero
  - This applies to the on-screen preview and the printed PDF. It's a change to the ACAS Report Reader code inside the workbench.

## 2.2.0 - 2026-12-04

- **ACAS Report Reader updated to v1.3.0** (was v1.2.1), with everything in that release:
  - a Reports tab with a live preview, plus new reports: Executive summary, Scan summary by file, Overdue findings, Exceptions and tracked items, multi-host worksheets and Scan health
  - statuses and notes for each fix and each host: Open, Waiting on vendor, POA&M, Risk accepted, False positive or Done, with ticket number, POA&M milestone date and notes
  - eMASS POA&M CSV export
  - a Scan health tab that checks each host's login status
  - Compare scans no longer counts findings as fixed on hosts with login problems
  - scan picking moved into Scan file details
- **System Summary follows the new ACAS statuses.**
  - Closed findings (Done, False positive, Risk accepted) are left out of the open counts. Before, only Done was.
  - Overdue uses the POA&M milestone date for POA&M items, matching the ACAS tool's own reports.
  - The ACAS card adds an **On POA&M** count, and the CSV adds "ACAS on POA&M" and "ACAS closed" columns ("ACAS done" is gone).
  - "Prepared by" from the ACAS tab now shows on the summary when the ACAS tab is open, not only after a reload.
- Backup and Restore include the new ACAS statuses, notes, tickets and milestones, since they're saved under the same `acasrr.` keys.
- STIG Comment Writer is unchanged at v1.3.5 (still the latest).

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
