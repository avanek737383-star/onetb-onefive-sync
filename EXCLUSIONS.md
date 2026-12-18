# Sync exclusions

`sync-exclusions.txt` is the canonical exclusion list for the
ONEFIVE -> ONETB mirror, in rsync `--exclude-from` format.

The future weekly sync job (Sundays 3 AM America/Detroit, not yet
created as of Dec 18, 2026) **must** consume this file:

```sh
rsync -rt --modify-window=2 \
  --exclude-from=/home/avanek/onetb-onefive-sync/sync-exclusions.txt \
  /media/onefive/ /media/onetb/
```

Additive only: no `--delete` without Andrew's explicit go-ahead.
Movies live only on ONETB and are never part of this sync direction.

## Exact-file exclusion: Smash Bros Ultimate OST MP3

Andrew's decision, Dec 18, 2026: "Record an exclusion so sync won't
recopy the Smash MP3."

- Excluded relative path (ONEFIVE -> ONETB):
  `00. All Music Playlists Revamped LOCAL/VGM - Full/Super Smash Bros Ultimate OST.mp3`
- The ONEFIVE copy remains and is the source of truth. It must not be
  deleted by sync tooling.
- The ONETB copy was deleted Dec 18, 2026; this exclusion keeps the
  mirror from copying it back.
- The canonical Opus OST
  (`Super Smash Bros. Ultimate Music OST Soundtrack.opus`) in the same
  folder is **not** excluded and mirrors to ONETB normally.

## Standing exclusions

`_TEMP/`, `09. Movies-TEMP/`, `.Spotlight-V100/`, `.fseventsd/`,
`System Volume Information/`, `$RECYCLE.BIN/`, `.DS_Store`, `._*`
(scratch trees and OS metadata, as used in the Dec 18, 2026 sync).

## Verification

`test_exclusions.py` runs an rsync dry-run against a fixture tree and
proves the exact MP3 is excluded while the canonical Opus and
neighboring VGM files are not.
