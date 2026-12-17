# ONETB / ONEFIVE Sync + Movie Service

In Progress (started December 17, 2026).

Andrew's plan: plug the 1 TB ONETB HDD into the NUC with the Sabrent
USB 3.1 to 2.5in SATA adapter arriving December 18, 2026, inventory
both drives, and make them identical on a schedule — a weekly mirror
(Sundays 3 AM America/Detroit) — then serve the movie library from
his own hardware with Jellyfin, tailnet-only.

Like a photocopier that only copies the pages that changed, and a
movie shelf that is his, not a streaming service's.

## Safety rules

- Inventory first, read-only. `inventory.py` never writes.
- No destructive sync, delete, or format without Andrew's explicit
  go-ahead in a live turn.
- Verify identity by file count, size, and hash sampling before any
  mirror is called identical.
- Jellyfin tailnet-only, never Funnel-exposed.

## Status

- v0.1.0: plan + read-only inventory/diff tool with tests.
- Next: Dec 18 adapter arrives; reminder 7 PM to plug drive into NUC;
  inventory ONETB vs ONEFIVE; decide mirror direction/scope with Andrew;
  schedule Sunday 3 AM mirror; stand up Jellyfin.
