$ErrorActionPreference = "Stop"

Write-Host "[1/4] Checking virtual environment..." -ForegroundColor Cyan
if (!(Test-Path ".venv/Scripts/python.exe")) {
    py -m venv .venv
    Write-Host "Created .venv" -ForegroundColor Green
} else {
    Write-Host ".venv already exists" -ForegroundColor Yellow
}

$pythonExe = ".venv/Scripts/python.exe"

Write-Host "[2/4] Upgrading pip..." -ForegroundColor Cyan
& $pythonExe -m pip install --upgrade pip

Write-Host "[3/4] Installing dependencies..." -ForegroundColor Cyan
& $pythonExe -m pip install -r requirements.txt

Write-Host "[4/4] Starting Streamlit app..." -ForegroundColor Cyan
& $pythonExe -m streamlit run app.py
