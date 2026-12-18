# Android runtime overlay (`env/`)

`env/` contains the files staged into the Antigravity application runtime. It is an Android-oriented Linux userspace overlay, not a desktop distribution.

## Runtime model

The application-private directory is the runtime home. The user prefix is `$PREFIX` (`$HOME/usr`), the core executable is under `$HOME/runtime/bin`, and shared user files are normally under `/storage/emulated/0`. The shared-storage mount is `noexec`; run scripts through their interpreter and keep native executables in the app-private runtime or prefix.

## Layout

| Path | Purpose |
| --- | --- |
| `overlay/` | Files copied into the runtime filesystem. |
| `overlay/etc/antigravity/` | Runtime policies and agent instructions. |
| `overlay/bin/` | Shell-facing helper commands. |
| `overlay/usr/` | Prefix assets and compatibility files. |

## Environment conventions

The launcher configures `PATH`, `HOME`, and `PREFIX`; runtime scripts must not replace them with desktop assumptions. Use `/system/bin/sh` as the guaranteed Android shell fallback. The core ports `45157` and `45158` are reserved for the release and development core instances.

## Privileged operations

Shizuku integration is available through `rish`. It is optional and requires a running Shizuku service. Use it only for operations that cannot be completed in the app sandbox, such as protected shared-storage access or package diagnostics.

## Maintenance

Keep overlay files portable, avoid hard-coded developer paths, and preserve executable permissions. Test changes with the runtime and environment module tests before creating a release.
