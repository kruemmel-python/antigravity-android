# KR Compile IDE Plugin für Antigravity auf Android

Dieses Plugin verbindet Antigravity mit der auf demselben Gerät installierten
**KR Compiler IDE** (`kr.compile`). Es unterstützt die KR Unified Language
(`.kr`) mit C++20, Rust, Go und Python.

> [!IMPORTANT]
> **KR Compiler IDE für Android ist erforderlich.** Installiere sie vor der
> Verwendung von `/kr` über die [KR Compiler IDE Release-Seite](https://github.com/kruemmel-python/KR-Compiler-Windows-x64-v4.3.1/releases/tag/v4.3.2).

## Funktionen

- `kr check <projekt>` prüft Symbolkollisionen, FFI-Grenzen und Entry Points.
- `kr new <Name>` erstellt Console-, SDL3- oder modulare Android-Projekte.
- `/kr <Name>` startet den Antigravity-Workflow und legt ein gemeinsames
  Android-KR-Projekt an; `/kr <Pfad>` prüft ein bestehendes Projekt.
- `kr doctor` prüft, ob KR Compiler IDE für Android installiert ist.
- `kr open` öffnet die KR Compiler IDE.
- `kr build <projekt> --target ANDROID` validiert und übergibt an die sichtbare
  IDE; es meldet **keinen** Erfolg, bevor die IDE tatsächlich gebaut hat.
- `kr status <projekt>` liest `KR_BUILD/build-result.json` und den Build-Log.

KR Compiler IDE 4.3.1 bietet keine öffentliche Headless-Compile-API und keinen
exportierten Build-Service. Das Plugin umgeht diese Android-Schutzgrenze nicht.
Lege Projekte deshalb in einem gemeinsamen Ordner ab, zum Beispiel
`/storage/emulated/0/Documents/KRProjects`, öffne sie in KR Compiler IDE und
baue dort das Ziel **ANDROID**.

## Struktur

```text
~/.gemini/config/plugins/kr-compile/
├── plugin.json
├── rules/AGENTS.md
└── skills/kr/
    ├── SKILL.md
    └── scripts/
        ├── kr          # Android-Launcher
        ├── kr_tool.py
        └── kr.cmd      # Windows-Kompatibilität
```

## Schnellstart

1. Antigravity nach der Installation oder Aktualisierung neu starten.
2. In einer neuen Unterhaltung `/kr KRSmokeTest` eingeben.
3. Antigravity legt das Projekt unter
   `/storage/emulated/0/Documents/KRProjects/KRSmokeTest` an und prüft es.
4. Danach das Öffnen von KR Compiler IDE bestätigen und dort **ANDROID** bauen.

Details zur Installation stehen in [INSTALLATION.md](INSTALLATION.md); die
Arbeitsregeln für Agenten in [skills/kr/SKILL.md](skills/kr/SKILL.md).
