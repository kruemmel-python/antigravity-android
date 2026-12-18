# Antigravity for Android v2.5.0

## Desktop parity update

* Updated the embedded ARM64 language server to the official Antigravity 2.41.1 core.
* The Android WebView loads the UI bundled by the active core through its short-lived authenticated bootstrap token. Conversations, workflows, MCP Apps, plugins, browser features, remote agents, and model support therefore use the same protocol version as desktop.
* Android-specific glibc, seccomp, resolver, PTY, and ARMv8.0 LSE compatibility support is retained. The new Go 1.28 runtime layout is validated and its obsolete legacy pre-initialization patch is skipped.

---

## Release assets

| File | Application ID | Runtime port | Description |
| :--- | :--- | :--- | :--- |
| **`antigravity.apk`** | `com.agy` | 45157 | Standard edition with the original Google account eligibility checks. |
| **`antigravity-region-bypass.apk`** | `com.agy` | 45157 | Edition with the account eligibility bypass enabled; a network tunnel or VPN may be required. |
| **`SHA256SUMS.txt`** | — | — | SHA-256 checksums for the release binaries. |

---

## Changes and fixes in v2.4.1

### Built-in web terminal and PTY spawner support (PR #19)

* Added a length-preserving PTY shell binary patch that redirects `/bin/bash` to `/bin///sh`, avoiding terminal failures on Android devices where `/bin/bash` is absent without changing ELF offsets.
* Added a resilient shell resolution order in `CoreEnvironment`: `$PREFIX/bin/bash`, `runtime/bin/bash`, and finally `/system/bin/sh`.
* Configured `TERM=xterm-256color` and `TERMINFO` from `$PREFIX/share/terminfo` so interactive terminal applications render correctly.

### Local package-build reliability

* Exported `ANDROID_DATA="${ANDROID_DATA:-/data}"` in `modules/builder/02_r_java.sh` and `modules/builder/06_package.sh`, preventing `aapt` `SIGABRT (134)` failures during ARM64 Android userspace builds.

---

## Key features introduced in v2.4.0

* Production builds no longer set `android:debuggable="true"`; debug flags are isolated to the `com.agy.dev` development build.
* The Storage Access Framework-only picker was replaced with the native Android chooser, including persistent read permissions for selected content.
* Added `liblse_compat.so` and `sigill_handler` to support ARMv8.0-A devices that lack LSE atomics, such as Snapdragon 680/685 devices.
* Replaced OAuth disk polling with direct core stdout capture and native browser intents.
* Added the `torch on` and `torch off` camera-flashlight commands.
* Added the low-footprint `agy-daemon` scheduler with delayed, periodic, file-watch, and notification tasks.
* Added **Copy Logs** and **Save Logs** actions to the core startup-failure screen.
* Split the build pipeline into `modules/patches`, `modules/runner`, and `modules/builder`; compiler input is supplied through argument files to avoid `ARG_MAX` / `E2BIG` failures.

---

## Upgrade compatibility

All builds use the project's stable signing key. They can be installed over previous 2.x versions without deleting user projects in `Documents`, the runtime environment, or active sessions.
