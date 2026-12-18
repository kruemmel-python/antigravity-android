# Web layer (`web/`)

The web layer contains the Android-specific UI integration around the Antigravity interface. With v2.5, the active core serves the primary UI; this directory supplies Android bootstrap code, bridge scripts, patches, and build-time validation.

## Layout

| Path | Purpose |
| --- | --- |
| `src/` | Maintained source snippets and patches. |
| `src.manifest` | Ordered bundle manifest. |
| `generated/` | Build output consumed by the APK; do not edit it manually. |
| `build.sh` | Builds the declared bundles. |
| `patch_main.py` | Applies deterministic compatibility patches to the upstream main bundle. |

## Build process

`web/build.sh` reads `src.manifest`, concatenates declared source snippets, optionally wraps a bundle in an IIFE, and writes the result to `generated/`. It avoids a duplicate IIFE wrapper when a snippet already has one. The build performs `node --check` validation when Node.js is available.

Manifest directives:

```text
bundle iife <path>  # Bundle wrapped in an IIFE
bundle <path>       # Direct concatenation
src/<path>          # Source file added to the active bundle
```

## Android bridge

`AppHtmlInjector` supplies the WebView with a restrictive Content Security Policy and the configuration required to contact the local core. `window.Android` and `window.AndroidBridge` expose only required host operations, including UI-ready signaling, error reporting, theme changes, desktop mode, directory selection, and blob saving. Calls that alter native state require the bridge token.

Important injected values include:

* `window.__APP_CONFIG__` for application and workspace configuration.
* `window.__AG_ENDPOINTS__` for local core endpoints.
* `window.__AG_CSRF__` for core request authentication.
* `window.__AG_HOST_THEME__` and `window.__AG_RESOLVED_THEME__` for initial theme selection.
* `window.__AG_NATIVE_BRIDGE_TOKEN__` for privileged bridge calls.

## Bundled patches

* `boot/theme-bootstrap.js` applies the theme before first render.
* `bridge.core.js` supplies process compatibility, endpoint discovery, CSRF injection, and request routing.
* `patches/web_optimizations.js` applies mobile viewport and touch optimizations.
* `patches/touch_model_menu.js` adapts hover-oriented model menus to touch input.
* `patches/theme_sync.js` forwards UI theme changes to Android.
* `patches/startup_ready.js` signals first usable render and reports JavaScript failures.

## Main-bundle patching

`patch_main.py` checks for existing patch markers before changing the upstream bundle. It adds the Android desktop-mode control and normalizes the Antigravity logo treatment. Because the target bundle is compiled and minified, update its signatures carefully and validate the generated output after every upstream core update.

## Validation

Run the web self-test from the repository root:

```bash
bash web/tests/test_web_build.sh
```

The test uses an isolated copy, records the source `main.js` checksum, runs the builder and patcher, checks generated paths, and verifies that the source bundle remains unchanged.
