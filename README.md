# Calculator App (Tkinter)

Simple Windows calculator app built with Python and Tkinter.

Structure:
- src/main.py  -- Tkinter UI entrypoint
- src/calc.py  -- Calculator logic (testable)
- tests/       -- pytest unit tests for logic
- assets/      -- optional icons (place calculator.ico here)
- scripts/     -- helper build scripts
- build/       -- packaging helper files (Inno Setup script)
- .github/     -- CI workflow

Quick start (development)
1. Create and activate a virtual environment (PowerShell):
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
2. Install dev dependencies:
   pip install --upgrade pip
   pip install -r requirements.txt
3. Run tests:
   pytest -q
4. Run the app:
   python .\src\main.py

Packaging (create single-file exe with PyInstaller)
- From project root (PowerShell), with venv available, run the helper script:
  .\scripts\build_exe.ps1
- Or run the command directly:
  .\.venv\Scripts\python.exe -m PyInstaller --onefile --windowed --name CalculatorApp --icon .\assets\calculator.ico --add-data ".\assets;assets" src\main.py
- The produced exe will be in dist\CalculatorApp.exe

Installer (optional)
- An example Inno Setup script is provided at build\installer.iss. Use Inno Setup Compiler (ISCC.exe) to build the installer:
  ISCC.exe build\installer.iss
- The installer output folder is configured as dist-installer (edit the .iss if you prefer a different path).

CI
- A GitHub Actions workflow is provided at .github\workflows\build.yml to build on windows-latest and upload the dist/ directory as an artifact.

Notes and security
- The calculator currently uses a lightweight eval-based evaluator in src\calc.py. Avoid feeding untrusted expressions. Consider replacing eval with a proper expression parser for increased safety before wide distribution.
- Code-signing the exe is recommended for production releases to reduce SmartScreen warnings.

If you'd like, next steps are:
- Provide a real icon at assets\calculator.ico (recommended) or I can add a placeholder
- Run the build script locally and verify dist\CalculatorApp.exe
- Optionally create the installer using Inno Setup and test on a clean VM
