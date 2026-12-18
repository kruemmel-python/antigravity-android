# Android build module (`modules/builder`)

The builder creates signed Android APKs without relying on Gradle. It generates configuration, compiles Java sources, packages resources, stages the runtime, and signs the final archive.

## Pipeline

| Stage | Script | Purpose |
| --- | --- | --- |
| 1 | `01_gen_config.py` | Generates `BuildConfig.java`, generated resources, and the manifest from `config/app.env`. |
| 2 | `02_r_java.sh` | Generates Android resource bindings. |
| 3 | `03_compile_java.sh` | Compiles application and generated Java source through an argument file. |
| 4 | `04_dex.sh` | Converts class files to DEX through an argument file. |
| 5 | `05_stage_assets.py` | Stages core, runtime, environment, and web assets. |
| 6 | `06_package.sh` | Packages, aligns, signs, and verifies the APK. |

## Configuration

`config/app.env` is the single source of truth for application IDs, ports, Android API levels, app version, and core version. `APP_VERSION_NAME` must match the release tag without its leading `v`. The generated manifest must not be edited directly.

## Build commands

```bash
# Standard release edition
bash build.sh

# Region-bypass release edition
bash build.sh --region-bypass

# Development edition
bash build.sh --dev
```

The standard outputs are `dist/antigravity.apk` and `dist/antigravity-region-bypass.apk`. Generate `SHA256SUMS.txt` from these exact files for a release.

## Required tools

The CI workflow installs Java 17, Python 3, Android `aapt`, `zipalign`, `apksigner`, and the repository's Android platform and R8 inputs. Local builds require equivalent tools. Set `ANDROID_DATA` when building inside Android userspace; the build scripts already provide a safe default.

## Tests

```bash
bash modules/builder/tests/run_all.sh
```
