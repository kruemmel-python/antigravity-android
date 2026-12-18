# Core module (`modules/core`)

This module stores, validates, stages, and patches the upstream ARM64 `language_server` core used by the Android application.

## Layout

| Path | Purpose |
| --- | --- |
| `pristine/` | Immutable upstream core archive. |
| `spec/version.env` | Expected upstream core version. |
| `spec/checksums.json` | Integrity metadata for tracked core inputs. |
| `validate/verify_pipeline.py` | Validates the staged binary and required patch signatures. |
| `seed/` | Files copied into the initial runtime environment. |
| `certs/` | Certificate and trust-store assets. |

## Version and integrity

The Android application version and upstream core version are intentionally separate. Update `spec/version.env`, `spec/checksums.json`, and the pristine archive together when importing a new core. The build pipeline checks the archive before staging it; an unexpected checksum is a release blocker.

## Staging and patching

The pristine archive is never modified. The release build extracts a temporary working copy and applies the patch groups from `modules/patches`. The validator confirms the expected binary signatures after patching and checks that optional patches are skipped only for documented runtime layouts.

## Runtime requirements

The core is an ARM64 glibc executable running in an Android/Bionic application. The surrounding runtime provides the loader, glibc assets, resolver configuration, certificates, seccomp-related compatibility handling, PTY support, and ARMv8.0 LSE compatibility support.

## Verification

Run the core validation from the repository root:

```bash
python modules/core/validate/verify_pipeline.py
```

Run the module test suite with:

```bash
bash modules/core/tests/run_all.sh
```
