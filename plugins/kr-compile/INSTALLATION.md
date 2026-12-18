# Installation: KR Compile IDE Plugin für Antigravity auf Android

## Voraussetzungen

- Antigravity für Android
- KR Compiler IDE 4.3.1 oder kompatibel (`kr.compile`), erhältlich über die
  [KR Compiler IDE Release-Seite](https://github.com/kruemmel-python/KR-Compiler-Windows-x64-v4.3.1/releases/tag/v4.3.2)
- Ein für beide Apps sichtbarer Projektordner, empfohlen:
  `/storage/emulated/0/Documents/KRProjects`

## Plugin installieren

1. Das ZIP in Antigravity unter **Customizations → Plugins** importieren.
2. Falls die installierte Ausgabe keinen Importdialog anbietet, den Ordner
   `kr-compile` nach `~/.gemini/config/plugins/` entpacken.
3. Optional den Terminal-Starter einrichten:

   ```sh
   mkdir -p ~/.gemini/antigravity/bin
   cp ~/.gemini/config/plugins/kr-compile/skills/kr/scripts/kr \
      ~/.gemini/antigravity/bin/kr
   chmod 700 ~/.gemini/antigravity/bin/kr
   ```

4. Antigravity neu starten und in **Customizations** nach **KR Compile IDE**
   suchen.

## Funktionsprüfung

1. Antigravity neu starten oder das Plugin aktualisieren.
2. In einer neuen Unterhaltung `/kr KRSmokeTest` eingeben.
3. Antigravity legt das Projekt unter
   `/storage/emulated/0/Documents/KRProjects/KRSmokeTest` an und prüft es.
4. Danach `kr open` bestätigen, um KR Compiler IDE zu starten.

Ein Build ist erst erfolgreich, wenn `kr status` ein erfolgreiches
`KR_BUILD/build-result.json` meldet. Der Assistent kann den öffentlichen
Launcher der IDE aufrufen, nutzt aber keinen nicht vorhandenen Headless-Dienst.

## Fehlerbehebung

- **`/kr` fehlt:** Antigravity nach dem Update neu starten. Der Skillordner
  muss `skills/kr/` heißen; dadurch wird `/kr` registriert.
- **`kr` nicht gefunden:** Den Starter aus Schritt 3 einrichten oder
  `python3 <pluginpfad>/skills/kr/scripts/kr_tool.py` ausführen.
- **Compiler nicht gefunden:** KR Compiler IDE installieren und `kr doctor`
  erneut ausführen.
- **Build fehlgeschlagen:** `kr status <projekt>` ausführen, nur Quelldateien
  außerhalb von `KR_BUILD` ändern, mit `kr check` prüfen und erneut in der IDE
  bauen.
