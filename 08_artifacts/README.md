# Research snapshots

The latest packaged checkpoint is [Fin-Training-research-review-2026-12-11.zip](../Fin-Training-research-review-2026-12-11.zip) at the repository root. It contains the committed project documents, catalogs, code and small evidence fixtures under a `Fin-Training/` directory. Git metadata, older ZIPs, environment files and caches are excluded. The ZIP is a snapshot, not an automatically synchronized view of later edits.

The adjacent `.zip.sha256` file records its SHA-256 checksum and the source commit. Only the latest ZIP is retained in the workspace and current repository tree; Git history preserves previous revisions. Large datasets and checkpoints belong outside this planning workspace, referenced by manifests and hashes when execution begins.


To refresh after research is committed, run `python3 08_artifacts/build_snapshot.py --date YYYY-MM-DD`, substituting the intended local snapshot date. The script verifies committed contents and ZIP integrity, writes the checksum/source commit, and removes older root snapshots. Commit/push the ZIP and checksum afterward. If the date changes, update the latest-package links before the source commit. Ongoing edits after packaging are not included until refreshed again.
