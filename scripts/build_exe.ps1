# scripts/build_exe.ps1
# PowerShell build script to create a single-file Windows exe using the project's virtualenv and PyInstaller.
# Run from project root: .\scripts\build_exe.ps1

$ErrorActionPreference = 'Stop'
$root = Get-Location
$venvPy = Join-Path -Path $root -ChildPath '.venv\Scripts\python.exe'
if (-Not (Test-Path $venvPy)) {
    Write-Error "Virtualenv python not found at $venvPy. Create a venv with: python -m venv .venv"
    exit 1
}

# Ensure PyInstaller is installed in the venv
& $venvPy -m pip install --upgrade pip
& $venvPy -m pip install -r .\requirements.txt

# Build options
$icon = ".\assets\calculator.ico"
$entry = ".\src\main.py"
$outName = "CalculatorApp"

# If the assets folder exists, add it to the bundle. Use Windows-specific path separator ";" for add-data.
$addData = ''
if (Test-Path ".\\assets") {
    # Format: <SRC_PATH>;<DEST_DIR_INSIDE_EXE>
    $addData = '--add-data ".\\assets;assets"'
}

# Run PyInstaller to create a one-file, windowed executable
$arguments = @('-m','PyInstaller','--onefile','--windowed', "--name=$outName", "--icon=$icon")
if ($addData -ne '') {
    # addData provided as flag/value pair
    $arguments += '--add-data'
    $arguments += '.\\assets;assets'
}
$arguments += $entry

Write-Host "Running: $venvPy $($arguments -join ' ')"
& $venvPy @arguments

Write-Host "Build finished. Check the dist\$outName.exe file."