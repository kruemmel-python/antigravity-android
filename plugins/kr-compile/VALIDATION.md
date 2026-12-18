# Android-Validierung

Die Zielumgebung enthält KR Compiler IDE 4.3.1 als Paket `kr.compile`.

Geprüft wurde:

1. Die öffentliche Launcher-Aktivität `kr.compile/.MainActivity` ist vorhanden.
2. Es existiert kein exportierter Build-Service und kein öffentliches
   Compile-Intent. Daher kann Antigravity keinen vertrauenswürdigen Headless-
   Build anfordern.
3. `kr check`, `kr new` und `kr status` arbeiten ausschließlich mit dem
   Projektordner und dessen `KR_BUILD`-Ergebnis.

End-to-End auf dem Gerät:

```sh
kr doctor
kr new TestApp --type console --dir /storage/emulated/0/Documents/KRProjects
kr check /storage/emulated/0/Documents/KRProjects/TestApp
kr open
# In KR Compiler IDE ANDROID bauen.
kr status /storage/emulated/0/Documents/KRProjects/TestApp
```

Der letzte Schritt muss ein von KR Compiler IDE erzeugtes
`KR_BUILD/build-result.json` auswerten.
