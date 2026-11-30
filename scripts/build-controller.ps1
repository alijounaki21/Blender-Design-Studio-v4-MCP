$ErrorActionPreference = "Stop"

# PowerShell 5.1-compatible MSVC + Windows SDK discovery for Rust's MSVC target.
$projectRoot = Split-Path -Parent $PSScriptRoot
$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
$sdkRoot = "${env:ProgramFiles(x86)}\Windows Kits\10"

Write-Host "`n=== Blender Design Studio: Rust controller build ===" -ForegroundColor Cyan

if (-not (Test-Path -LiteralPath $vswhere -PathType Leaf)) {
    throw "Visual Studio Installer vswhere.exe was not found: $vswhere"
}

$vs = & $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath |
    Select-Object -First 1
if (-not $vs) { throw "The MSVC x64/x86 component is not registered with Visual Studio." }

$msvcRoot = Join-Path $vs "VC\Tools\MSVC"
if (-not (Test-Path -LiteralPath $msvcRoot -PathType Container)) {
    throw "MSVC toolset directory is missing: $msvcRoot"
}

$toolset = Get-ChildItem -LiteralPath $msvcRoot -Directory |
    Where-Object {
        (Test-Path -LiteralPath (Join-Path $_.FullName "bin\Hostx64\x64\link.exe") -PathType Leaf) -and
        (Test-Path -LiteralPath (Join-Path $_.FullName "bin\Hostx64\x64\cl.exe") -PathType Leaf) -and
        (Test-Path -LiteralPath (Join-Path $_.FullName "lib\x64\libcmt.lib") -PathType Leaf)
    } |
    Sort-Object { try { [version]$_.Name } catch { [version]'0.0' } } -Descending |
    Select-Object -First 1

if (-not $toolset) { throw "A complete MSVC x64 compiler/linker/runtime toolset was not found." }

$bin = Join-Path $toolset.FullName "bin\Hostx64\x64"
$linker = Join-Path $bin "link.exe"
$msvcLib = Join-Path $toolset.FullName "lib\x64"

$sdkLibRoot = Join-Path $sdkRoot "Lib"
$sdkIncludeRoot = Join-Path $sdkRoot "Include"
if (-not (Test-Path -LiteralPath $sdkLibRoot -PathType Container)) {
    throw "Windows SDK Lib directory is missing: $sdkLibRoot"
}

$sdk = Get-ChildItem -LiteralPath $sdkLibRoot -Directory |
    Where-Object {
        $v = $_.Name
        (Test-Path -LiteralPath (Join-Path $_.FullName "um\x64\kernel32.lib") -PathType Leaf) -and
        (Test-Path -LiteralPath (Join-Path $_.FullName "ucrt\x64\ucrt.lib") -PathType Leaf) -and
        (Test-Path -LiteralPath (Join-Path (Join-Path $sdkIncludeRoot $v) "um\Windows.h") -PathType Leaf) -and
        (Test-Path -LiteralPath (Join-Path (Join-Path $sdkIncludeRoot $v) "ucrt\stdio.h") -PathType Leaf)
    } |
    Sort-Object { try { [version]$_.Name } catch { [version]'0.0' } } -Descending |
    Select-Object -First 1

if (-not $sdk) { throw "No Windows SDK version with matching x64 UM/UCRT libraries and headers was found." }

$sdkVersion = $sdk.Name
$sdkLib = $sdk.FullName
$sdkInclude = Join-Path $sdkIncludeRoot $sdkVersion
$umLib = Join-Path $sdkLib "um\x64"
$ucrtLib = Join-Path $sdkLib "ucrt\x64"

Write-Host "[PASS] Visual Studio: $vs" -ForegroundColor Green
Write-Host "[PASS] MSVC toolset: $($toolset.Name)" -ForegroundColor Green
Write-Host "[PASS] Linker: $linker" -ForegroundColor Green
Write-Host "[PASS] Windows SDK: $sdkVersion" -ForegroundColor Green

# Configure this PowerShell process only; no machine/user PATH or registry changes.
$env:PATH = "$bin;$env:PATH"
$libPaths = @($msvcLib, $umLib, $ucrtLib)
if ($env:LIB) { $libPaths += $env:LIB }
$env:LIB = $libPaths -join ';'

$includePaths = @(
    (Join-Path $toolset.FullName "include"),
    (Join-Path $sdkInclude "ucrt"),
    (Join-Path $sdkInclude "shared"),
    (Join-Path $sdkInclude "um"),
    (Join-Path $sdkInclude "winrt")
)
if ($env:INCLUDE) { $includePaths += $env:INCLUDE }
$env:INCLUDE = $includePaths -join ';'

$env:VCToolsInstallDir = "$($toolset.FullName)\"
$env:WindowsSdkDir = "$sdkRoot\"
$env:WindowsSDKVersion = "$sdkVersion\"
$env:CARGO_TARGET_X86_64_PC_WINDOWS_MSVC_LINKER = $linker

$cargoManifest = Join-Path $projectRoot "rust-controller\Cargo.toml"
if (-not (Test-Path -LiteralPath $cargoManifest -PathType Leaf)) {
    throw "Rust controller manifest is missing: $cargoManifest"
}

Push-Location $projectRoot
try {
    & cargo build --release --manifest-path ".\rust-controller\Cargo.toml"
    $buildExitCode = $LASTEXITCODE
}
finally {
    Pop-Location
}

if ($buildExitCode -ne 0) { throw "Cargo build failed with exit code $buildExitCode." }

$exe = Join-Path $projectRoot "rust-controller\target\release\blender-controller.exe"
if (-not (Test-Path -LiteralPath $exe -PathType Leaf)) {
    throw "Cargo returned success but the expected executable is missing: $exe"
}

Write-Host "`nBUILD SUCCESS" -ForegroundColor Green
Write-Host "Controller: $exe"
