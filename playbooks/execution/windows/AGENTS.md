# Windows Blender execution (PowerShell)

No extra launcher/add-on is required. Adapt only if the active shell is not PowerShell.

## Locate Blender

```powershell
$blender = $env:BLENDER_EXE
if (-not $blender -or -not (Test-Path -LiteralPath $blender -PathType Leaf)) {
    $blender = (Get-Command blender.exe -ErrorAction SilentlyContinue | Select-Object -First 1).Source
}
if (-not $blender) {
    $blender = (Get-ChildItem "$env:ProgramFiles\Blender Foundation" -Directory -ErrorAction SilentlyContinue | ForEach-Object { Join-Path $_.FullName 'blender.exe' } | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } | Select-Object -First 1)
}
if (-not $blender) { throw 'Blender not found; request the installed blender.exe path.' }
& $blender --version
```

Set `$buildScript`, `$projectDir`, `$blendFile`, `$inspectScript` to actual absolute project-local paths. Run only the applicable command:

```powershell
# New scene
& $blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python $buildScript -- --output-dir $projectDir
# Edit existing scene; script must preserve loaded scene and save a new file
& $blender --background --disable-autoexec $blendFile --python-exit-code 1 --python $buildScript -- --output-dir $projectDir
# Read-only inspection
& $blender --background --disable-autoexec $blendFile --python-exit-code 1 --python $inspectScript
```

Blender option ordering matters: `--python-exit-code 1` precedes `--python`; the `.blend` is loaded before script execution. Check exit codes after every run. Do not use `--enable-autoexec` for unknown projects or change execution policies. For Bash/WSL, use equivalent syntax and consistent path mappings. Windows installs are commonly under `C:\Program Files\Blender Foundation\Blender *\blender.exe`; also check PATH and `BLENDER_EXE`.
