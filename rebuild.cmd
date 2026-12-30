@echo off
setlocal
cd /d "%~dp0"

set "PY="
where py >nul 2>nul
if not errorlevel 1 (
  py -3 --version >nul 2>nul
  if not errorlevel 1 set "PY=py -3"
)
if not defined PY (
  python --version >nul 2>nul
  if not errorlevel 1 set "PY=python"
)
if not defined PY (
  if exist "C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" set "PY=C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
)
if not defined PY (
  echo Python 3 was not found.
  echo Please install Python 3, then run this file again.
  if not defined NO_PAUSE pause
  exit /b 1
)

%PY% tools\build.py
if errorlevel 1 (
  echo.
  echo Build failed. Read the error above.
  if not defined NO_PAUSE pause
  exit /b 1
)

echo.
echo Done. Refresh the preview page or open index.html in your browser.
if not defined NO_PAUSE pause
exit /b 0
