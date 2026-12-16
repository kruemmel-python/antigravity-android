# KR Compile IDE Plugin für Antigravity — v1.2.0

## Slash-Befehl

- Neuer Slash-Befehl `/kr` zum Starten oder Prüfen eines KR-Projekts in
  Antigravity.
- `/kr <Name>` erstellt ein gemeinsames Android-KR-Projekt;
  `/kr <Pfad>` prüft ein vorhandenes Projekt.
- Das Skill-Verzeichnis heißt nun `skills/kr/`, damit Antigravity den Befehl
  korrekt registriert.

## 1.1.1

## Android-Anpassung

- Bereinigtes Android-Paket ohne Python-Testartefakte.

- Erkennt die installierte KR Compiler IDE für Android (`kr.compile`, getestet
  gegen Version 4.3.1).
- Fügt einen POSIX-Launcher `kr` für das Antigravity-Terminal hinzu.
- Unterstützt `kr doctor`, `kr open`, lokale KR-Validierung, Projektvorlagen
  und die Auswertung von Android-Build-Ergebnissen.
- `kr build --target ANDROID` validiert das Projekt und beschreibt den
  transparenten Handoff an die sichtbare KR-IDE.

## Sicherheits- und Kompatibilitätsgrenze

Die KR-IDE exportiert keinen öffentlichen Headless-Compile-Dienst. Das Plugin
greift nicht auf geschützten App-Speicher zu und behauptet nie einen Build,
bevor `KR_BUILD/build-result.json` ihn bestätigt.
