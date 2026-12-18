# Antigravity Android application layer (`app/`)

`app/` is the native Android host for Antigravity v2.5+ on ARM64. It launches and supervises the `language_server` core, hosts the Chromium WebView UI, exposes local Android capabilities through the System Gateway, and integrates with notifications, power management, clipboard, storage, and Shizuku/rish.

## Architecture

```mermaid
flowchart TD
  MA[MainActivity] --> CSS[CoreServerService]
  MA --> WV[WebViewHost]
  CSS --> CPS[CoreProcessSupervisor]
  CPS --> CL[CoreLauncher]
  CPS --> CRP[CoreReadyProbe]
  CPS --> OUW[OpenUrlWatcher]
  CPS --> LS[language_server]
  CSS --> SGS[SystemGatewayServer]
  SGS --> GD[GatewayDispatcher]
  GD --> NH[NotificationHandler]
  GD --> BH[BrowserHandler]
  GD --> PH[PowerHandler]
  GD --> CH[ClipboardHandler]
  GD --> DH[DeviceHandler]
  GD --> EH[ExecHandler]
```

## Core lifecycle (`com.agy.core`)

The Linux/glibc `language_server` runs on Android through `libloader.so` and `liblse_compat.so`. `CoreServerService` is a `dataSync` foreground service that holds a partial wake lock, manages the core supervisor, local gateway, and `agy-daemon`, and writes combined core output to `files/logs/core.log` and `LogRingBuffer`.

`CoreLauncher` unpacks and verifies the core before launch. It removes orphaned `language_server` processes to prevent fixed-port conflicts. `CoreProcessSupervisor` applies an exponential restart policy with up to three retries; its crash counter resets after a sustained healthy period. `CoreReadyProbe` polls the local HTTPS endpoint with a 60-second timeout and validates the pinned core certificate. `OpenUrlWatcher` detects OAuth URLs from core output and opens them in the system browser because Google authentication is not supported in an embedded WebView.

## UI and WebView (`com.agy.ui`)

Startup has two phases: `MainActivity` first displays the lightweight native splash view while the core starts, then `WebViewHost` loads the core-provided interface once the local HTTPS server is ready. `WebViewHost.loadApp()` obtains a one-time bootstrap token from `POST /auth/mint` and opens `https://127.0.0.1:<port>/#t=<token>`. This keeps the UI and core protocol versions aligned.

`FileDownloader` handles ordinary downloads and Base64 blobs. It supports the Storage Access Framework, folder selection, and persisted URI grants.

## System Gateway (`com.agy.gateway`)

`SystemGatewayServer` listens only on `127.0.0.1:45161`, with a `+2` fallback port if needed. It bridges the Linux environment and Android APIs.

| Gateway command | Handler | Purpose |
| --- | --- | --- |
| `notify` | `NotificationHandler` | Create, update, and cancel Android notifications. |
| `open_url` | `BrowserHandler` | Open external URLs and documents. |
| `wakelock` | `PowerHandler` | Acquire and release named partial wake locks. |
| `clipboard`, `clipboard_set` | `ClipboardHandler` | Read and write the system clipboard on the UI thread. |
| `system_info`, `vibrate`, `toast` | `DeviceHandler` | Device telemetry and native user feedback. |
| `exec` | `ExecHandler` | Execute `/system/bin/sh` or privileged `rish` commands with timeout and stream capture. |

## Security boundaries

* The gateway is loopback-only and requires an authenticated bridge token for privileged requests.
* The WebView is configured with a restrictive CSP and with JavaScript interfaces scoped to required native operations.
* Production builds are non-debuggable; development builds use the isolated `com.agy.dev` package.
* Core TLS uses certificate pinning to prevent local endpoint substitution.

## Build output

`modules/builder/01_gen_config.py` derives `BuildConfig.java`, generated resources, and the final manifest from `config/app.env`. Do not edit generated files in build directories; update the source configuration instead.
