<div align="center">

  <p>
    <b>English</b>
  </p>

  <br/>

  <img src="docs/assets/logo.png" alt="Antigravity" width="88" height="88" style="border-radius: 20px;" />

  # Antigravity for Android

> [!WARNING]
> **The project is temporarily paused for several months because the maintainer is unavailable.**
> *(Project is temporarily on hold for several months due to developer workload).*

**Autonomous AI development environment running natively on Android & ARM64.**

  [![Android](https://img.shields.io/badge/Android-7.0%2B-3DDC84?style=flat-square&logo=android&logoColor=white)](https://android.com)
  [![Arch](https://img.shields.io/badge/ARM64-v8.0--A%2B-blue?style=flat-square)](https://arm.com)
  [![Release](https://img.shields.io/badge/Version-2.5.0-blueviolet?style=flat-square)](https://github.com/kruemmel-python/antigravity-android/releases)
  [![License](https://img.shields.io/badge/License-Apache_2.0-orange?style=flat-square)](LICENSE)

  <br/>

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero_dark.png">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/hero_light.png">
    <img alt="Antigravity Interface" src="docs/assets/hero_dark.png" width="100%" style="border-radius: 12px; border: 1px solid rgba(128,128,128,0.2);" />
  </picture>

</div>

---

### Overview

**Antigravity for Android** brings autonomous agentic coding directly to mobile hardware.

No PRoot, chroot, or virtualization overhead. Antigravity runs **bare-metal inside native Android userspace (Bionic)**, using the full read/write speed of UFS storage and physical CPU cores. Driven by Gemini models, the agent inspects repositories, authors code across multiple files, compiles binaries, and runs tests completely on-device.

---

### Highlights in v2.5

* **Desktop Feature Parity Core:** Updated to the official Antigravity 2.41.1 ARM64 core. The current Hub UI is served by the core itself, keeping Android on the same feature and protocol revision as desktop.
* **Modular Core:** Clean separation into six standalone subsystems (`modules/*`) with independent test suites.
* **Native Splash:** Canvas-based dot animation that saves approximately 40 MB of RAM and starts immediately.
* **Desktop Mode:** Instant Appearance setting for tablets, external keyboards, and Samsung DeX.
* **Universal ARMv8.0-A Support:** Transparent atomic and SIMD emulation through `liblse_compat.so` for older CPUs.
* **Background Micro-Daemon:** Lightweight `agy-daemon` with a cron scheduler, file watcher, and AI task queue.

---

### Key Features

* **Autonomous Agent:** Plans tasks, edits code across project trees, executes shell tools, and fixes build errors.
* **Elevated Control (Shizuku):** Direct ADB-level operations (`uid=2000`) without root for package installs and system diagnostics.
* **Built-in `pkg` Manager:** Installs development runtimes (`git`, `python`, `node`, `clang`) from Termux repositories.
* **Adaptive Viewports:** Touch-first mobile UI with an optional desktop layout.
* **In-Place Upgrades:** A consistent keystore allows APK upgrades without losing sessions or workspace data.

---

### Quick Start

1. **Download an APK** from [Releases](https://github.com/kruemmel-python/antigravity-android/releases):
   * `antigravity.apk` — standard release with the original Google account checks.
   * `antigravity-region-bypass.apk` — release with the account eligibility bypass enabled.
2. **Grant storage permission** (`All Files Access`). Optionally enable Shizuku for ADB access.
3. **Install runtimes** through the terminal or agent:
   ```bash
   pkg update && pkg install git python nodejs
   ```

---

### Bundled Android Plugins

#### KR Compile IDE

The bundled [`plugins/kr-compile`](plugins/kr-compile) plugin adds the `/kr` workflow for creating and validating KR Unified Language projects on Android.

> [!IMPORTANT]
> **KR Compiler IDE for Android is required** to open and build KR projects. Download it from the [KR Compiler IDE release page](https://github.com/kruemmel-python/KR-Compiler-Windows-x64-v4.3.1/releases/tag/v4.3.2) before installing the plugin.

Install the plugin from `plugins/kr-compile` through **Customizations → Plugins**, then restart Antigravity. Use `/kr MyProject` to create a shared project under `/storage/emulated/0/Documents/KRProjects`.

---

### Building and Testing

```bash
# Build standard release APK (dist/antigravity.apk):
bash build.sh

# Build release APK with region bypass (dist/antigravity-region-bypass.apk):
bash build.sh --region-bypass

# Run all test suites:
bash test_all_modules.sh
```

---

### Repository Structure

```text
antigravity/
├── config/             # App constants, environment paths, and AI rules
├── modules/            # Decoupled core modules
│   ├── core/           # Binary unpacking, glibc loader, shims, SHA-256 manifest
│   ├── patches/        # Binary patch engine (syscall emulation, resolver, SIGILL)
│   ├── io/             # I/O support
│   ├── env/            # Path resolution, diagnostics, logs, and CLI tools
│   ├── builder/        # Gradle-free APK builder
│   └── runner/         # Runtime preparation, port probing, and E2E tests
├── app/                # Android host app (native splash, WebView, system bridges)
├── web/                # Web frontend, desktop-mode toggle, and themes
├── env/                # Bionic userspace, Termux overlay, pkg manager, and LSE compatibility
├── plugins/            # Bundled Antigravity plugins
│   └── kr-compile/     # `/kr` workflow for KR Compiler IDE on Android
├── docs/assets/        # Screenshots, banners, and diagrams
├── build.sh            # Root APK build script
└── test_all_modules.sh # Test suite for all modules
```

> [!TIP]
> Each module in `modules/`, `app/`, `web/`, and `env/` includes a dedicated `README.md` with technical documentation.

---

<div align="center">
  <sub>Licensed under the <a href="LICENSE">Apache 2.0 License</a></sub>
</div>
