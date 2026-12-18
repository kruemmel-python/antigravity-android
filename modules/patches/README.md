# Core patch module (`modules/patches`)

This module applies and verifies narrowly scoped compatibility patches to a temporary copy of the upstream `language_server` binary. The archive in `modules/core/pristine` remains immutable.

## Patch groups

| Group | Purpose |
| --- | --- |
| `cli_gate` and `enterprise_auth` | Optional account-gate handling for the region-bypass edition. |
| `faccessat`, `fchmodat` | Android-compatible syscall handling. |
| `sigill_handler` | ARMv8.0-A instruction compatibility support. |
| `resolv_redirect` | Resolver configuration redirection. |
| `pty_shell` | Android shell fallback for the embedded terminal. |
| `crash_suppressor` | Legacy runtime handling when required by the core version. |

## Safety requirements

Patches must be deterministic, length-aware where binary offsets matter, and idempotent. Every change needs a matching validation signature and test. A patch may be skipped only when the validator recognizes the target core layout as not requiring it.

## Verification

```bash
python modules/patches/tests/test_full_pipeline.py
bash modules/patches/tests/run_all.sh
```

Never edit the pristine archive in place. Investigate checksum differences before updating patch metadata.
