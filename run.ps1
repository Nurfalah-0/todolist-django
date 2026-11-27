# Start the catat. to-do list on http://127.0.0.1:8000
# Uses the project virtualenv, so the right Django version is always loaded.
Set-Location -Path $PSScriptRoot
$venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    Write-Error "Virtualenv tidak ditemukan. Jalankan dulu: py -3.14 -m venv .venv, lalu .venv\Scripts\python.exe -m pip install -r requirements.txt"
    exit 1
}
& $venvPython manage.py runserver 127.0.0.1:8000 @args
