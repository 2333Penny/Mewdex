$arch = if ($env:PROCESSOR_ARCHITEW6432) { $env:PROCESSOR_ARCHITEW6432 } else { $env:PROCESSOR_ARCHITECTURE }
$key = if ($arch -eq 'ARM64') { 'win-arm64' } else { 'win-x64' }
$exe = Join-Path $env:USERPROFILE ".mewdex/rc1-$key/python/python.exe"
& $exe -I -B -X utf8 (Join-Path $PSScriptRoot 'entry.py') @args
exit $LASTEXITCODE
