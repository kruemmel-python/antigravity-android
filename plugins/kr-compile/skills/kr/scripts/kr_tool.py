#!/data/user/0/com.agy/files/usr/bin/python3
"""KR Unified Language companion for Antigravity on Android and Windows."""

import os
import sys
import re
import json
import argparse
import subprocess
from pathlib import Path

ANDROID_PACKAGE = "kr.compile"
ANDROID_ACTIVITY = "kr.compile/.MainActivity"


def is_android() -> bool:
    """True on Android; KR_PLATFORM is retained for host-side validation."""
    return os.environ.get("KR_PLATFORM", "").lower() == "android" or Path("/system/bin/getprop").is_file()


def android_package_path() -> str | None:
    """Return the public APK path only when the installed package is visible."""
    pm = Path("/system/bin/pm")
    if not pm.is_file():
        return None
    try:
        result = subprocess.run(
            [str(pm), "path", ANDROID_PACKAGE], text=True,
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False,
        )
    except OSError:
        return None
    for line in result.stdout.splitlines():
        if line.startswith("package:"):
            return line.partition(":")[2]
    return None

# --- Templates ---

TEMPLATE_CONSOLE = """#include <iostream>
#include <cstdint>

// KR Unified Language (C++20, Rust, Go)

// Rust: Pure mathematical computation
fn rust_add(a: i32, b: i32) -> i32 {
    a + b
}

// Go: Validation & logging logic
func go_log_result(val int32) bool {
    println("Go: Result calculated ->", val)
    return val > 0
}

// C++: Entry point & coordination
int main() {
    std::cout << "=== KR Unified Language Console ===" << std::endl;
    int32_t sum = rust_add(40, 2);
    bool ok = go_log_result(sum);
    std::cout << "Status: " << (ok ? "SUCCESS" : "FAIL") << " (Result=" << sum << ")" << std::endl;
    return ok ? 0 : 1;
}
"""

TEMPLATE_GUI = """#include <SDL3/SDL.h>
#include <SDL3/SDL_main.h>
#include <cstdint>
#include <iostream>

// KR Unified Language with SDL3 GUI

fn rust_calculate_color(frame: i32) -> u32 {
    let r = ((frame * 3) % 255) as u32;
    let g = ((frame * 5) % 255) as u32;
    let b = ((frame * 7) % 255) as u32;
    (r << 16) | (g << 8) | b
}

func go_frame_step(currentFrame int32) int32 {
    return currentFrame + 1
}

int main(int argc, char* argv[]) {
    if (!SDL_Init(SDL_INIT_VIDEO)) {
        std::cerr << "SDL_Init failed: " << SDL_GetError() << std::endl;
        return 1;
    }

    SDL_Window* window = SDL_CreateWindow("KR Unified SDL3", 640, 480, SDL_WINDOW_RESIZABLE);
    SDL_Renderer* renderer = SDL_CreateRenderer(window, NULL);

    bool running = true;
    int32_t frame = 0;
    SDL_Event event;

    while (running) {
        while (SDL_PollEvent(&event)) {
            if (event.type == SDL_EVENT_QUIT) {
                running = false;
            }
        }

        uint32_t color = rust_calculate_color(frame);
        uint8_t r = (color >> 16) & 0xFF;
        uint8_t g = (color >> 8) & 0xFF;
        uint8_t b = color & 0xFF;

        SDL_SetRenderDrawColor(renderer, r, g, b, 255);
        SDL_RenderClear(renderer);
        SDL_RenderPresent(renderer);

        frame = go_frame_step(frame);
        SDL_Delay(16);
        if (frame > 300) running = false; // Demo run
    }

    SDL_DestroyRenderer(renderer);
    SDL_DestroyWindow(window);
    SDL_Quit();
    return 0;
}
"""

TEMPLATE_MODULAR_KRPROJECT = """[project]
name = "{name}"
version = "1.0.1"
entry = "main.kr"
target = "ANDROID"

[modules]
paths = ["app", "gui", "compute", "research", "orchestration", "storage"]

[dependencies]
sdl3 = true
vcpkg = []

[build]
opt_level = 3
arm64_baseline = "armv8-a"
"""

TEMPLATE_MODULAR_MAIN = """#include <iostream>
#include <cstdint>

// Root coordinator for modular KR project: {name}

fn rust_compute_core(val: i64) -> i64 {
    val * val + 7
}

func go_orchestrate_task(id uint64) bool {
    println("Go: Task admitted ->", id)
    return true
}

int main(int argc, char* argv[]) {
    std::cout << "=== Modular KR Project: {name} ===" << std::endl;
    int64_t res = rust_compute_core(42);
    go_orchestrate_task(1001);
    std::cout << "Computed Core Result: " << res << std::endl;
    return 0;
}
"""

# --- Parser & Validator ---

RE_RUST_FN = re.compile(r'^\s*(?:pub\s+)?fn\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\((.*?)\)(?:\s*->\s*([^{]+))?', re.MULTILINE)
RE_GO_FUNC = re.compile(r'^\s*func\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\((.*?)\)(?:\s*([^{]+))?', re.MULTILINE)
RE_CPP_FUNC = re.compile(r'^\s*(?:inline\s+|static\s+|virtual\s+|explicit\s+)*([a-zA-Z0-9_:<>\*&]+)\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(([^)]*)\)\s*(?:const)?\s*(?:noexcept)?\s*\{', re.MULTILINE)

CPP_IGNORED_NAMES = {'if', 'while', 'for', 'switch', 'catch', 'sizeof', 'decltype'}

def validate_kr_content(content: str, filename: str = "main.kr", require_entry: bool = True):
    diagnostics = []
    symbols = {} # name -> (lang, line, sig)
    main_count = 0

    lines = content.splitlines()

    # Detect Rust functions
    for m in RE_RUST_FN.finditer(content):
        name = m.group(1)
        params = m.group(2).strip()
        ret = (m.group(3) or "()").strip()
        line_no = content[:m.start()].count('\n') + 1
        if name in symbols:
            prev_lang, prev_line, _ = symbols[name]
            diagnostics.append(f"ERROR: Collision! Symbol '{name}' defined in Rust (line {line_no}) already defined in {prev_lang} (line {prev_line}).")
        symbols[name] = ('Rust', line_no, f"fn {name}({params}) -> {ret}")
        if name == 'main':
            main_count += 1

    # Detect Go functions
    for m in RE_GO_FUNC.finditer(content):
        name = m.group(1)
        params = m.group(2).strip()
        ret = (m.group(3) or "void").strip()
        line_no = content[:m.start()].count('\n') + 1
        if name in symbols:
            prev_lang, prev_line, _ = symbols[name]
            diagnostics.append(f"ERROR: Collision! Symbol '{name}' defined in Go (line {line_no}) already defined in {prev_lang} (line {prev_line}).")
        symbols[name] = ('Go', line_no, f"func {name}({params}) {ret}")
        if name == 'main':
            main_count += 1
            diagnostics.append(f"WARNING: 'func main()' defined in Go (line {line_no}). In KR, prefer C++ 'int main()' as the sole entry point.")

    # Detect C++ functions
    for m in RE_CPP_FUNC.finditer(content):
        ret = m.group(1).strip()
        name = m.group(2).strip()
        params = m.group(3).strip()
        # A Rust `fn name() {}` or Go `func name() {}` declaration also fits
        # the broad C++ pattern syntactically.  It is already handled by its
        # language-specific matcher and must not be added a second time.
        if ret in {'fn', 'func'} or name in CPP_IGNORED_NAMES:
            continue
        line_no = content[:m.start()].count('\n') + 1
        if name in symbols:
            prev_lang, prev_line, _ = symbols[name]
            diagnostics.append(f"ERROR: Collision! Symbol '{name}' defined in C++ (line {line_no}) already defined in {prev_lang} (line {prev_line}).")
        symbols[name] = ('C++', line_no, f"{ret} {name}({params})")
        if name == 'main':
            main_count += 1

    if require_entry and main_count == 0:
        diagnostics.append("WARNING: No 'main()' function detected. KR projects need exactly one entry point.")
    elif main_count > 1:
        diagnostics.append(f"ERROR: Multiple entry points detected ({main_count} main functions). Exactly one main() is allowed.")

    # Check for panic! or unwrap() in Rust
    for i, line in enumerate(lines, 1):
        if 'panic!' in line:
            diagnostics.append(f"WARNING: Line {i}: 'panic!' found. Rust code in KR should return error codes instead of panicking.")
        if '.unwrap()' in line:
            diagnostics.append(f"WARNING: Line {i}: '.unwrap()' found. Prefer pattern matching or default values to avoid FFI panics.")

    return diagnostics, symbols

def cmd_validate(path_str: str):
    target = Path(path_str).resolve()
    if target.is_dir():
        files = list(target.rglob("*.kr"))
        project_check = True
        if not files:
            print(f"No .kr files found in directory: {target}")
            return False
    elif target.is_file():
        files = [target]
        project_check = False
    else:
        print(f"File or directory not found: {path_str}")
        return False

    all_ok = True
    print(f"\n🔍 Validating {len(files)} KR file(s)...")
    for f in files:
        print(f"\n--- Checking: {f.name} ({f}) ---")
        try:
            content = f.read_text(encoding="utf-8")
        except Exception as e:
            print(f"Failed to read {f}: {e}")
            all_ok = False
            continue

        # In a modular project only its root main.kr must define an entry
        # point. Module files are intentionally entry-point-free.
        diags, symbols = validate_kr_content(
            content, f.name, require_entry=not project_check or f.name == "main.kr"
        )
        print(f"Symbols detected ({len(symbols)}):")
        for sym_name, (lang, line, sig) in symbols.items():
            print(f"  [{lang:>4}] L{line:<4} {sig}")

        if not diags:
            print("✅ Syntax & Cross-Language FFI validation PASSED. No errors detected.")
        else:
            print(f"\nDiagnostics ({len(diags)}):")
            has_error = False
            for d in diags:
                print(f"  {d}")
                if d.startswith("ERROR:"):
                    has_error = True
            if has_error:
                all_ok = False

    return all_ok

def cmd_new(name: str, ptype: str, dest_dir: str):
    root = Path(dest_dir).resolve() / name
    if root.exists():
        print(f"Directory already exists: {root}")
        return False

    root.mkdir(parents=True, exist_ok=True)
    if ptype == "console":
        (root / "main.kr").write_text(TEMPLATE_CONSOLE, encoding="utf-8")
        print(f"Created KR Console project at: {root}")
    elif ptype == "gui":
        (root / "main.kr").write_text(TEMPLATE_GUI, encoding="utf-8")
        (root / "kr-gui-target.txt").write_text("gui\n", encoding="utf-8")
        print(f"Created KR SDL3 GUI project at: {root}")
    elif ptype == "modular":
        # The KR source itself contains C++/Rust/Go braces.  Using str.format()
        # would interpret those as placeholders, so substitute only the intended
        # project-name marker.
        (root / "main.kr").write_text(TEMPLATE_MODULAR_MAIN.replace("{name}", name), encoding="utf-8")
        (root / f"{name.lower()}.krproject").write_text(TEMPLATE_MODULAR_KRPROJECT.format(name=name), encoding="utf-8")
        for folder in ["app", "gui", "compute", "research", "orchestration", "storage", "contracts", "tests"]:
            d = root / folder
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{folder}_mod.kr").write_text(f"// Module {folder} for {name}\n", encoding="utf-8")
        print(f"Created Modular Enterprise KR project at: {root}")
    else:
        print(f"Unknown template type: {ptype}")
        return False

    print(f"Project initialized successfully. You can open this directory in KR Compiler IDE.")
    return True

def cmd_status(project_path: str):
    root = Path(project_path).resolve()
    build_dir = root / "KR_BUILD"
    if not build_dir.exists():
        print(f"No KR_BUILD directory found in {root}. Project has not been compiled yet.")
        return

    result_json = build_dir / "build-result.json"
    log_file = build_dir / "build.log"
    if not log_file.exists():
        # Compatibility with older Android-oriented project layouts.
        log_file = build_dir / "build.log.txt"

    print(f"\n📊 Build Status for: {root.name}")
    if result_json.exists():
        try:
            data = json.loads(result_json.read_text(encoding="utf-8"))
            status = "SUCCESS ✅" if data.get("success") else "FAILED ❌"
            print(f"Status:   {status}")
            print(f"Target:   {data.get('target', 'UNKNOWN')}")
            print(f"Artifact: {data.get('artifact', 'None')}")
        except Exception as e:
            print(f"Error reading build-result.json: {e}")
    else:
        print("build-result.json: Not found")

    if log_file.exists():
        lines = log_file.read_text(encoding="utf-8", errors="replace").splitlines()
        print(f"\nBuild Log ({len(lines)} lines) - Last 15 lines:")
        for line in lines[-15:]:
            print(f"  {line}")
    else:
        print("build.log.txt: Not found")


def find_compiler_home(explicit_home: str | None = None) -> Path | None:
    """Find a Windows KR Compiler installation containing its bundled runtime."""
    candidates = [explicit_home, os.environ.get("KR_COMPILER_HOME"),
                  r"H:\\KR-Compiler\\KR-Compiler-Windows-x64-v4.3.2",
                  r"C:\\KR-Compiler\\KR-Compiler-Windows-x64-v4.3.2",
                  r"H:\\KR-Compiler\\KR-Compiler-Windows-x64-v4.3.1",
                  r"C:\\KR-Compiler\\KR-Compiler-Windows-x64-v4.3.1"]
    for candidate in candidates:
        if not candidate:
            continue
        root = Path(candidate).expanduser().resolve()
        if (root / "runtime" / "jdk" / "bin" / "java.exe").is_file() and (root / "dist" / "KR-Compiler-IDE.jar").is_file():
            return root
    return None


def cmd_doctor(explicit_home: str | None = None):
    if is_android():
        package_path = android_package_path()
        print("Platform:         Android")
        print(f"KR package:       {ANDROID_PACKAGE}")
        print(f"KR APK:           {package_path or 'not visible'}")
        print("Build interface:  KR Compiler IDE app (interactive)")
        if package_path:
            print("Ready: open the KR Compiler IDE with `kr open`, then select the project folder and build ANDROID.")
            return True
        print("KR Compiler IDE was not found. Install package kr.compile first.")
        return False

    root = find_compiler_home(explicit_home)
    if root is None:
        print("KR Compiler IDE was not found. Set KR_COMPILER_HOME or pass --compiler-home.")
        return False
    java = root / "runtime" / "jdk" / "bin" / "java.exe"
    jar = root / "dist" / "KR-Compiler-IDE.jar"
    stamp = root / "toolchain" / "kr-toolchain.stamp"
    print(f"KR_COMPILER_HOME: {root}")
    print(f"Runtime:          {java}")
    print(f"Compiler JAR:     {jar}")
    print(f"Toolchain:        {'ready' if stamp.is_file() else 'stamp missing'}")
    return stamp.is_file()


def cmd_build(project_path: str, target: str, explicit_home: str | None = None):
    project = Path(project_path).resolve()
    if not project.is_dir():
        print(f"Project directory not found: {project_path}")
        return False

    if is_android():
        if target != "ANDROID":
            print(f"Target {target} is not available through the Android KR Compiler IDE. Use --target ANDROID.")
            return False
        if not cmd_validate(str(project)):
            print("Build handoff stopped because KR validation reported errors.")
            return False
        print("\nKR Compiler IDE exposes no public headless compile service on Android.")
        print("The project passed local validation and is ready for the visible IDE handoff:")
        print(f"  1. Open KR Compiler IDE and select: {project}")
        print("  2. Choose Build and target ANDROID.")
        print("  3. Return here and run `kr status <project>` to inspect KR_BUILD.")
        cmd_open()
        # Do not report a build success until the IDE has actually produced
        # KR_BUILD/build-result.json. This intentionally remains non-zero.
        return False

    root = find_compiler_home(explicit_home)
    if root is None:
        print("KR Compiler IDE was not found. Set KR_COMPILER_HOME or pass --compiler-home.")
        return False

    java = root / "runtime" / "jdk" / "bin" / "java.exe"
    jar = root / "dist" / "KR-Compiler-IDE.jar"
    if not (root / "toolchain" / "kr-toolchain.stamp").is_file():
        print(f"KR toolchain is incomplete: {root / 'toolchain'}")
        return False

    cache = project / "KR_BUILD" / ".cache"
    cache.mkdir(parents=True, exist_ok=True)
    command = [str(java), f"-Djava.io.tmpdir={cache}", "-cp", str(jar),
               "kr.compile.KrCliMain", str(project), target]
    env = os.environ.copy()
    toolchain_bin = root / "toolchain" / "bin"
    env["PATH"] = str(toolchain_bin) + os.pathsep + env.get("PATH", "")
    print("Running KR Compiler CLI:")
    print("  " + " ".join(f'\"{part}\"' if " " in part else part for part in command))
    result = subprocess.run(command, cwd=root, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.stdout:
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
    if result.returncode == 0:
        print("KR build completed successfully.")
        return True
    print(f"KR build failed with exit code {result.returncode}.")
    cmd_status(str(project))
    return False

def cmd_open(explicit_home: str | None = None):
    if is_android():
        if not android_package_path():
            print("KR Compiler IDE was not found. Install package kr.compile first.")
            return False
        am = Path("/system/bin/am")
        command = [str(am), "start", "-n", ANDROID_ACTIVITY]
        try:
            result = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, check=False)
        except OSError as exc:
            print(f"Could not request KR Compiler IDE launch: {exc}")
            return False
        if result.returncode == 0:
            print("Opened KR Compiler IDE. Select the project folder in the IDE.")
            return True
        print("Could not open KR Compiler IDE from this shell. Open it from the Android launcher instead.")
        if result.stdout:
            print(result.stdout.strip())
        return False

    root = find_compiler_home(explicit_home)
    if root is None:
        print("KR Compiler IDE was not found. Set KR_COMPILER_HOME or pass --compiler-home.")
        return False
    launcher = root / "Start-KR-IDE.bat"
    if not launcher.is_file():
        print(f"KR IDE launcher not found: {launcher}")
        return False
    print(f"Launching KR Compiler IDE: {launcher}")
    subprocess.Popen(["cmd.exe", "/c", str(launcher)], cwd=root)
    return True

def main():
    parser = argparse.ArgumentParser(description="KR Compiler IDE & Language Companion Tool")
    subparsers = parser.add_subparsers(dest="cmd", help="Subcommand")

    p_check = subparsers.add_parser("check", help="Check and validate .kr syntax and FFI rules")
    p_check.add_argument("path", help="Path to .kr file or project directory")

    p_new = subparsers.add_parser("new", help="Create a new KR project template")
    p_new.add_argument("name", help="Project name")
    p_new.add_argument("--type", choices=["console", "gui", "modular"], default="console", help="Project type")
    p_new.add_argument("--dir", default=".", help="Directory to create project in")

    p_status = subparsers.add_parser("status", help="Inspect KR_BUILD status and logs")
    p_status.add_argument("path", default=".", nargs="?", help="Project path")

    p_build = subparsers.add_parser("build", help="Build with the Windows CLI or hand off a validated project to Android KR Compiler IDE")
    p_build.add_argument("path", default=".", nargs="?", help="Project directory")
    p_build.add_argument("--target", choices=["WINDOWS", "LINUX", "ANDROID"], default="ANDROID" if is_android() else "WINDOWS")
    p_build.add_argument("--compiler-home", help="Windows KR Compiler IDE directory; ignored on Android")

    p_doctor = subparsers.add_parser("doctor", help="Check the installed Android app or the Windows KR Compiler runtime")
    p_doctor.add_argument("--compiler-home", help="Windows KR Compiler IDE directory; ignored on Android")

    p_open = subparsers.add_parser("open", help="Open KR Compiler IDE on Android or Windows")
    p_open.add_argument("--compiler-home", help="Windows KR Compiler IDE directory; ignored on Android")
    p_launch = subparsers.add_parser("launch", help="Alias for `kr open`")
    p_launch.add_argument("--compiler-home", help="Windows KR Compiler IDE directory; ignored on Android")

    args = parser.parse_args()

    if args.cmd == "check":
        ok = cmd_validate(args.path)
        sys.exit(0 if ok else 1)
    elif args.cmd == "new":
        ok = cmd_new(args.name, args.type, args.dir)
        sys.exit(0 if ok else 1)
    elif args.cmd == "status":
        cmd_status(args.path)
    elif args.cmd == "build":
        ok = cmd_build(args.path, args.target, args.compiler_home)
        sys.exit(0 if ok else 1)
    elif args.cmd == "doctor":
        ok = cmd_doctor(args.compiler_home)
        sys.exit(0 if ok else 1)
    elif args.cmd in {"open", "launch"}:
        ok = cmd_open(args.compiler_home)
        sys.exit(0 if ok else 1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
