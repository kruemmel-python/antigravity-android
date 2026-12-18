# I/O module (`modules/io`)

This module provides safe file, archive, and transfer operations used by the Antigravity runtime and build pipeline.

## Design goals

* Work with Android application-private storage and shared storage.
* Preserve file names, permissions, and checksums where applicable.
* Avoid assumptions about desktop-only utilities or writable system locations.
* Produce actionable errors for unavailable providers, denied URI access, and malformed archives.

## Storage handling

Android document providers expose content through URIs rather than ordinary filesystem paths. The native application layer obtains persisted URI permissions where possible; shell-facing tools should treat those grants as the source of authority. Shared storage may be unavailable, protected, or mounted `noexec`.

## Archives and integrity

Archive extraction must reject path traversal, preserve expected directory structure, and verify checksums for release inputs. Do not write unverified content into the runtime core location.

## Tests

```bash
bash modules/io/tests/run_all.sh
```
