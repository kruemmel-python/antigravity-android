# Environment module (`modules/env`)

The environment module builds and maintains the Android-native userspace that runs alongside the core. It installs the overlay, exposes command-line helpers, and provides the bridge to Android system functions.

## Responsibilities

* Prepare the application-private runtime and `$PREFIX` layout.
* Install shell commands such as notifications, task scheduling, and diagnostics.
* Configure the bridge to the local System Gateway.
* Maintain Android-safe paths, certificates, terminal information, and runtime defaults.

## CLI helpers

The module contains the implementation behind user-facing commands such as `agy-notify`, `agy-daemon`, and system helpers. They communicate with the loopback gateway rather than directly assuming desktop services are present.

## Gateway connection

The gateway endpoint and authentication material are discovered from runtime configuration. Commands must not bind reserved core ports or expose services beyond localhost.

## Development rules

* Quote shared-storage paths because they may contain spaces.
* Invoke scripts through `bash`, `sh`, or `python`; shared storage is mounted `noexec`.
* Do not embed release secrets in source-controlled configuration.
* Keep compatibility with ARMv8.0-A devices and Android's Bionic environment.

## Tests

```bash
bash modules/env/tests/run_all.sh
```
