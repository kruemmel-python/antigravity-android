@echo off
rem Windows compatibility wrapper. On Android use the adjacent `kr` shell script.
setlocal
set "KR_TOOL=%~dp0kr_tool.py"

rem When copied to %%USERPROFILE%%\.gemini\antigravity\bin, locate the
rem installed plugin without depending on a fixed user profile path.
if not exist "%KR_TOOL%" set "KR_TOOL=%~dp0..\..\config\plugins\kr-compile\skills\kr-compile\scripts\kr_tool.py"

if not exist "%KR_TOOL%" (
  echo KR Compile plugin helper was not found. Reinstall the plugin or set up kr.cmd again. 1>&2
  exit /b 1
)

python "%KR_TOOL%" %*
