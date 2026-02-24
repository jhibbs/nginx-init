Param(
  [ValidateSet('dist','editable')]
  [string]$Mode = 'dist',

  [switch]$TestPyPI
)

$ErrorActionPreference = 'Stop'

Set-Location (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location ..

Write-Host "Building pip package ($Mode)..."

python -m pip install -U pip build twine | Out-Null

if (Test-Path .\dist) { Remove-Item -Recurse -Force .\dist }

if ($Mode -eq 'editable') {
  python -m pip install -e .
  Write-Host "Installed editable. Try: nginx-init -v" 
  exit 0
}

python -m build
python -m twine check dist\*

if ($TestPyPI) {
  Write-Host "To upload to TestPyPI:" 
  Write-Host "  python -m twine upload --repository testpypi dist\*" 
} else {
  Write-Host "To upload to PyPI:" 
  Write-Host "  python -m twine upload dist\*" 
}
