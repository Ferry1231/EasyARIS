# Offline Replay Fixture: Assumption Narrowing & Automatic Stale Propagation

This fixture tests transitive DAG staleness propagation in `ledger_validator.py`:
- Core assumption `ASM-001` has been narrowed and incremented to `version: 2`.
- Downstream lemma `CLM-001` still records `dependency_versions: {"ASM-001": 1}`.
- Downstream theorem `CLM-002` depends on `CLM-001`.
- Downstream empirical observation `CLM-003` depends on `CLM-002`.

Running `ar_cli.py validate --workspace <copy> --propagate-stale` must transitively mark `CLM-001`, `CLM-002`, and `CLM-003` as `stale: true`, log a `claims_marked_stale` event to `events.jsonl`, and cause `state_manager.py` to block `DECIDE -> WRITE_MODULAR` until every stale claim is re-verified.
