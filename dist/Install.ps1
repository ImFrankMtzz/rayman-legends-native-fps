[CmdletBinding(SupportsShouldProcess)]
param(
    [string]$GameDirectory,
    [ValidateSet('60', '120', '180', 'Restore', 'Status')]
    [string]$Mode
)

$ErrorActionPreference = 'Stop'
if (!$GameDirectory) {
    $launcher = 'HKLM:\SOFTWARE\WOW6432Node\Ubisoft\Launcher\Installs\410'
    $GameDirectory = (Get-ItemProperty -LiteralPath $launcher -Name InstallDir -ErrorAction SilentlyContinue).InstallDir
    if (!$GameDirectory) {
        $GameDirectory = Read-Host 'Rayman Legends game folder'
    }
}
$GameDirectory = (Resolve-Path -LiteralPath $GameDirectory).ProviderPath
$exe = Join-Path $GameDirectory 'Rayman Legends.exe'
$backup = "$exe.native-fps-original"
if (!(Test-Path -LiteralPath $exe -PathType Leaf)) {
    throw "Rayman Legends.exe was not found in $GameDirectory"
}
if (!$Mode) {
    Write-Host "Game folder: $GameDirectory"
    $Mode = Read-Host 'Choose 60, 120, 180, Restore, or Status'
}

$patches = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'patches.json') -Raw | ConvertFrom-Json
$installedHash = (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash
$installedPreset = $patches.presets.PSObject.Properties | Where-Object { $_.Value.sha256 -eq $installedHash }
if ($Mode -eq 'Status') {
    if ($installedHash -eq $patches.stock) { Write-Output 'Supported clean Ubisoft Connect build' }
    elseif ($installedPreset) { Write-Output "Native FPS $($installedPreset.Name) preset" }
    else { Write-Output 'Unrecognized executable' }
    Write-Output "SHA-256 $installedHash"
    return
}
if ($installedHash -ne $patches.stock -and !$installedPreset) {
    throw "Unsupported or modified executable. No files written. SHA-256 $installedHash"
}

if ($Mode -eq 'Restore') {
    if ($installedHash -eq $patches.stock) {
        Write-Output 'The original executable is already installed.'
        return
    }
    $expectedHash = $patches.stock
} else {
    $preset = $patches.presets.PSObject.Properties[$Mode].Value
    if (!$preset) { throw 'Choose 60, 120, 180, Restore, or Status.' }
    $expectedHash = $preset.sha256
    if ($installedHash -eq $expectedHash) {
        Write-Output "The $Mode FPS preset is already installed."
        return
    }
}

if (Get-Process -Name 'Rayman Legends' -ErrorAction SilentlyContinue) {
    throw 'Close Rayman Legends before changing the executable.'
}
$cleanSource = if ($installedHash -eq $patches.stock) { $exe } else { $backup }
if ((Get-FileHash -LiteralPath $cleanSource -Algorithm SHA256).Hash -ne $patches.stock) {
    throw 'The original executable backup failed verification.'
}
if ((Test-Path -LiteralPath $backup) -and (Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash -ne $patches.stock) {
    throw 'An unexpected file already exists at the backup path.'
}

if (!$PSCmdlet.ShouldProcess($exe, "Apply $Mode")) { return }
[byte[]]$bytes = [IO.File]::ReadAllBytes($cleanSource)
if ($Mode -ne 'Restore') {
    [Array]::Resize([ref]$bytes, [int]$preset.length)
    foreach ($chunk in $preset.chunks) {
        $data = [Convert]::FromBase64String($chunk[1])
        [Array]::Copy($data, 0, $bytes, [int]$chunk[0], $data.Length)
    }
}
$temp = Join-Path $GameDirectory ('.rayman-native-fps-' + [Guid]::NewGuid().ToString('N') + '.tmp')
try {
    [IO.File]::WriteAllBytes($temp, $bytes)
    if ((Get-FileHash -LiteralPath $temp -Algorithm SHA256).Hash -ne $expectedHash) {
        throw 'Generated executable failed verification.'
    }
    if ((Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash -ne $installedHash) {
        throw 'The executable changed while the patch was being prepared.'
    }
    if (!(Test-Path -LiteralPath $backup)) {
        [IO.File]::Copy($cleanSource, $backup, $false)
    }
    [IO.File]::Replace($temp, $exe, [NullString]::Value)
} finally {
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp }
}
if ($Mode -eq 'Restore') { Write-Output 'Original executable restored.' }
else { Write-Output "Installed the $Mode FPS preset." }
