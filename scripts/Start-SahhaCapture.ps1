param(
    [ValidateSet('check','self-check')]
    [string]$Mode = 'check'
)
$ErrorActionPreference = 'Stop'
$taskRepository = Split-Path -Parent $PSScriptRoot
$taskRunner = Join-Path $PSScriptRoot 'sahha-cloud-capture.mjs'
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    throw 'Existing Node.js is required. No software or policy changes were made.'
}
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    throw 'Existing FFmpeg is required. No software or policy changes were made.'
}
Push-Location -LiteralPath $taskRepository
try {
    & node $taskRunner $Mode
    if ($LASTEXITCODE -ne 0) {
        throw 'Capture check did not complete; inspect the saved receipt before continuing.'
    }
} finally {
    Pop-Location
}
