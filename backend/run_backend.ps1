# Run backend using the project's .venv
$venv = Join-Path $PSScriptRoot "..\.venv\Scripts\python.exe"
& $venv (Join-Path $PSScriptRoot "app.py")
