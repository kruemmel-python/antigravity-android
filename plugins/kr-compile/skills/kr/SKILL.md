---
name: kr
description: Starte, erstelle und prüfe ein KR Unified Language (.kr)-Projekt für KR Compiler IDE auf Android. Bei /kr <Name> wird ein neues Android-KR-Projekt angelegt; bei /kr <Pfad> wird das bestehende Projekt geprüft.
disable-model-invocation: true
---

# /kr – KR Compiler IDE für Android

Dieser Skill wird vom Nutzer mit `/kr` aufgerufen. KR Compiler IDE ist als
separate App installiert (`kr.compile`). Der Compiler stellt keinen
exportierten Headless-Build-Service bereit. Behaupte deshalb niemals einen
Build-Erfolg, bevor `KR_BUILD/build-result.json` dies bestätigt.

## Arbeitsverzeichnis

Projekte müssen in einem für Antigravity und KR Compiler IDE sichtbaren Ordner
liegen, beispielsweise `/storage/emulated/0/Documents/KRProjects`. Verwende
nicht den privaten Speicher einer der beiden Apps.

## KR-Regeln

- Verwende über Sprachgrenzen eindeutige Funktionsnamen.
- Übergebe nur C-ABI-kompatible Skalare oder Pointer plus Länge.
- Der Allokator behält Eigentum am Speicher; übergib keine `std::string` oder
  `std::vector` per Wert an Rust oder Go.
- Definiere genau einen Entry Point, normalerweise C++ `int main()`.
- Lass keine C++-Exceptions oder Rust-Panics über die FFI-Grenze gelangen.

## Verhalten von `/kr`

1. Werte das Argument aus:
   - `/kr <Name>`: Lege mit `kr new <Name> --type modular --dir
     /storage/emulated/0/Documents/KRProjects` ein neues Projekt an.
   - `/kr <Pfad>`: Verwende den Pfad, sofern er eine `.krproject`-Datei oder
     `main.kr` enthält.
   - `/kr` ohne Argument: Frage nach dem Projektnamen oder einem vorhandenen
     Projektpfad; lege nicht eigenmächtig ein Projekt mit einem Fantasienamen an.
2. Führe vor dem Öffnen stets `kr doctor` und danach `kr check <Projektpfad>`
   aus. Stoppe bei Fehlern und zeige die Ursache.
3. Fasse den Projektpfad und das Prüfergebnis zusammen. Biete anschließend
   `kr open` an. Das Öffnen der sichtbaren KR-IDE kann auf Android eine
   ausdrückliche Benutzerfreigabe oder den Android-Launcher erfordern.
4. Verwende ausschließlich einen gemeinsamen Speicherort unter
   `/storage/emulated/0/Documents/KRProjects`, damit Antigravity und KR
   Compiler IDE dasselbe Projekt sehen.

## Terminal-Workflow

```sh
kr doctor
kr new MeinProjekt --type modular --dir /storage/emulated/0/Documents/KRProjects
kr check /storage/emulated/0/Documents/KRProjects/MeinProjekt
kr open
# In KR Compiler IDE: Projekt auswählen und ANDROID bauen.
kr status /storage/emulated/0/Documents/KRProjects/MeinProjekt
```

`kr build <projekt> --target ANDROID` führt nur die lokale Prüfung und den
Handoff an die sichtbare KR-IDE aus. Korrigiere bei einem Build-Fehler
Quelldateien außerhalb von `KR_BUILD`, wiederhole `kr check`, baue in der IDE
erneut und lies anschließend `kr status`.
