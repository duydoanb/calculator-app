@echo off
:: scripts\build_exe.bat - build a one-file exe using the venv python and PyInstaller
if not exist .venv\Scripts\python.exe (
  echo Virtualenv not found. Create with: python -m venv .venv
  exit /b 1
)
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt

set ICON="assets\calculator.ico"
set ENTRY="src\main.py"
set OUTNAME=CalculatorApp

REM If assets exist, add them to the bundle
set ADDDATA=
if exist assets (
  set ADDDATA=--add-data ".\assets;assets"
)

.venv\Scripts\python.exe -m PyInstaller --onefile --windowed --name %OUTNAME% --icon %ICON% %ADDDATA% %ENTRY%

echo Build finished. Check dist\%OUTNAME%.exe
pause