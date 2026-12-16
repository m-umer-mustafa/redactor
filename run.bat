@echo off
setlocal
cd /d "%~dp0"
title The Redactor

if exist ".venv\Scripts\python.exe" goto launch

echo.
echo  First run: setting up The Redactor. This downloads about 600 MB once.
echo.

set "PY="
for %%V in (3.12 3.11 3.10) do (
  if not defined PY (
    py -%%V -c "import sys" >nul 2>&1 && set "PY=py -%%V"
  )
)
if not defined PY (
  python -c "import sys; sys.exit(0 if (3,10) <= sys.version_info[:2] <= (3,12) else 1)" >nul 2>&1 && set "PY=python"
)
if not defined PY (
  echo  Python 3.10, 3.11 or 3.12 is needed. Get it from https://www.python.org/downloads/
  echo  and tick "Add python.exe to PATH" while installing, then run this file again.
  pause
  exit /b 1
)

%PY% -m venv .venv || goto fail
".venv\Scripts\python.exe" -m pip install --upgrade pip >nul
".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto fail
".venv\Scripts\python.exe" -m spacy download en_core_web_lg || goto fail
".venv\Scripts\python.exe" generate_demo_data.py >nul 2>&1
echo.
echo  Setup finished. Sample documents to try are in the demo_data folder.
echo.

:launch
start "" ".venv\Scripts\pythonw.exe" main.py
exit /b 0

:fail
echo.
echo  Setup stopped with an error (shown above). Delete the .venv folder and try again.
pause
exit /b 1