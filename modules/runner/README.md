# Runtime runner module (`modules/runner`)

The runner module assembles and starts the Android-compatible core runtime. It is responsible for process setup, environment resolution, readiness checks, and diagnostics around `language_server`.

## Startup sequence

1. Prepare the private runtime directory and staged core files.
2. Resolve a usable shell in this order: `$PREFIX/bin/bash`, `runtime/bin/bash`, then `/system/bin/sh`.
3. Configure runtime environment variables, including `TERM=xterm-256color` and `TERMINFO` when available.
4. Start the core through the loader and wait for its loopback HTTPS endpoint.
5. Stream logs, detect OAuth URLs, and report failures to the Android host.

## Port allocation

The stable runtime uses port `45157`; the development runtime uses `45158`. The System Gateway has separate ports. Do not bind test services to these reserved ports.

## Diagnostics

Core output is retained in runtime logs and in the native application's ring buffer. The application exposes copy and save actions for startup-failure diagnostics. A failed readiness probe should include the resolved binary path, effective environment, and recent core output.

## End-to-end test

```bash
bash modules/runner/test_e2e.sh
```
