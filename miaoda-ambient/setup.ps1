$ErrorActionPreference = 'Stop'
$arch = if ($env:PROCESSOR_ARCHITEW6432) { $env:PROCESSOR_ARCHITEW6432 } else { $env:PROCESSOR_ARCHITECTURE }
$key = switch ($arch) {
    'AMD64' { 'win-x64' }
    'ARM64' { 'win-arm64' }
    default { throw 'Windows x64 or ARM64 required' }
}
$base = Join-Path $env:USERPROFILE '.mewdex'
$dest = Join-Path $base "rc1-$key"
$exe = Join-Path $dest 'python\python.exe'
function Get-MewdexFile($url, $hash, $file) {
    if (!$url.StartsWith('https://')) { throw 'HTTPS required' }
    & curl.exe -q -fsSL --proto '=https' --retry 2 --max-time 300 $url -o $file
    if ($LASTEXITCODE -ne 0 -or (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $hash) { throw 'Download or checksum failed' }
}
if (!(Test-Path -LiteralPath $exe)) {
    $work = Join-Path $base ([guid]::NewGuid().ToString())
    $stage = Join-Path $work 'dist'
    [void][IO.Directory]::CreateDirectory($stage)
    $row = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'runtime.lock') | Where-Object { $_.StartsWith("$key ") }
    $platform,$url,$hash,$wheel,$digest = $row.Split(' ')
    $archive = Join-Path $work 'python.tar.gz'
    $pillow = Join-Path $work 'pillow.zip'
    Get-MewdexFile $url $hash $archive
    Get-MewdexFile $wheel $digest $pillow
    & tar.exe -xzf $archive -C $stage
    if ($LASTEXITCODE -ne 0) { throw 'Python extraction failed' }
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    [IO.Compression.ZipFile]::ExtractToDirectory($pillow,(Join-Path $stage 'python\Lib\site-packages'))
    & (Join-Path $stage 'python\python.exe') -I -B -c 'from PIL import Image, ImageFont'
    if ($LASTEXITCODE -ne 0) { throw 'Pillow check failed' }
    [IO.Directory]::Move($stage,$dest)
    [IO.File]::Delete($archive)
    [IO.File]::Delete($pillow)
    [IO.Directory]::Delete($work)
}
& $exe -I -B -X utf8 (Join-Path $PSScriptRoot 'entry.py') @args
exit $LASTEXITCODE
