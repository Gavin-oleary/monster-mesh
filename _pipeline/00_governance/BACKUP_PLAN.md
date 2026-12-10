---
format: asot.creature_backup_plan
schema_version: 0.1.0
status: proposed; script written and dry-run only. Not scheduled until Gavin answers audit Q5
written: 2026-12-06
---
# Backup plan for Z:, X: and Spark outputs

## What was found (2026-12-06)
- Z: (299 GB used) and X: (689 GB used) are local disks on SAGE. No backup job exists: the only scheduled tasks with "backup" in the name are Windows' own registry/maintenance tasks.
- F: is the NAS (`\\<NAS_IP>`, "Personal Space-System pool"): **618 GB free**. That is less than Z: + X: (988 GB), so a full mirror of both does not fit.
- Spark job outputs (`~/trellis2_pipeline/jobs/out`, 329 MB) exist only on the Spark's disk.
- Robocopy is built in; restic, rclone are not installed (nothing needs installing for this plan).

## Sizes that matter
| Folder | Size | Replaceable? | Plan |
|---|---|---|---|
| `Z:\creatures-monsters` (incl. `_pipeline`) | 0.6 GB, growing | No | **Tier A, nightly** |
| `Z:\characters\production` | 65.7 GB | No | **Tier A, nightly** |
| `Z:\Rodin_Character_Models` | 34.2 GB | Paid outputs | **Tier A, nightly** |
| Staging project Config + project-owned Content (YPFull, Levels, Meshes, Textures, FORGOTTEN_REALMS, Blueprints, Python, MetaHumans, MH_*, future `ASOT`) | about 7-15 GB | No | **Tier A, nightly** |
| Spark `jobs/out` | 0.3 GB | Re-runnable, but slow and seeds may differ | **Tier A**: pulled to `Z:\creatures-monsters\_spark_mirror` each run |
| Staging project Fab packs (about 300 GB of Content) | 297 GB | Yes, re-download from Fab | Excluded |
| `Saved` (136 GB, 14.6 GB autosaves), DerivedDataCache, Intermediate | | Regenerated | Excluded |
| Rest of Z: (Claudes_Closet 182 GB, Voice 56 GB, sound 26 GB) and X: (Books, r20_export, New_tooling, DoMM...) | about 400 GB | Unknown | **Gavin's call**, outside this pipeline |
Tier A totals about 110-120 GB, leaving about 500 GB on the NAS.

## How
`tools/backup_creature_pipeline.ps1` (PowerShell + robocopy + the existing scp route to the Spark):
- **Additive** copy into `F:\ASOT_Backups\creature_pipeline\` (`/E`, never `/MIR` or `/PURGE`), so a deletion or a bad overwrite on Z:/X: can't wipe the backup. Pipeline stage versions are immutable folders, so additive copies are complete history.
- Logs per run in `F:\ASOT_Backups\creature_pipeline\_logs\`.
- Default is a **dry run** (`/L`); `-Run` copies.
- Excludes `__pycache__`, DerivedDataCache, Intermediate, `.git`.

Proposed schedule (needs Gavin's yes, PD-15): nightly at 03:00 local on SAGE, plus a run before every Gavin gate in the slice:
```powershell
Register-ScheduledTask -TaskName 'ASOT creature pipeline backup' -Trigger (New-ScheduledTaskTrigger -Daily -At 3am) `
  -Action (New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -ExecutionPolicy Bypass -File "Z:\creatures-monsters\_pipeline\tools\backup_creature_pipeline.ps1" -Run')
```
Restore test: once after the first real run, copy one creature package back to a scratch folder and run `creature_pipeline.py status` against it; fingerprints prove the copy is intact.

## Not covered
- A second copy off the NAS (offsite / cloud). Worth deciding once the pilot produces work that would hurt to lose.
- `D:\AI\ASOT_Unreal` already has its own `Tools/backup_project.py`; untouched here.
