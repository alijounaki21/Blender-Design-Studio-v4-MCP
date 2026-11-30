$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$required = @(
    "AGENTS.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "SKILL_INDEX.md",
    "MCP_PROTOCOL.md",
    "PERFORMANCE_INDEX.md",
    "QUALITY_BENCHMARK.md",
    "FIRST_RUN_PROMPT.md",
    "opencode.mcp.example.json",
    "playbooks\production\AGENTS.md",
    "playbooks\execution\mcp\AGENTS.md",
    "blender_toolkit\__init__.py",
    "rust-controller\Cargo.toml",
    "rust-controller\src\main.rs",
    "scripts\build-controller.ps1",
    "benchmarks\BASELINE_TEM_V3.md"
)
$failed = $false
Write-Host "=== Blender Design Studio v4.0 package verification ===" -ForegroundColor Cyan
foreach ($item in $required) {
    $path = Join-Path $root $item
    if (Test-Path -LiteralPath $path -PathType Leaf) {
        Write-Host "[PASS] $item" -ForegroundColor Green
    } else {
        Write-Host "[FAIL] $item" -ForegroundColor Red
        $failed = $true
    }
}
try {
    $jsonPath = Join-Path $root "opencode.mcp.example.json"
    $null = Get-Content -LiteralPath $jsonPath -Raw | ConvertFrom-Json
    Write-Host "[PASS] OpenCode MCP example is valid JSON" -ForegroundColor Green
} catch {
    Write-Host "[FAIL] OpenCode MCP example JSON: $($_.Exception.Message)" -ForegroundColor Red
    $failed = $true
}
if ($failed) { throw "Package verification failed. Do not install until missing files are resolved." }
Write-Host "PACKAGE STRUCTURE PASS" -ForegroundColor Green
Write-Host "This verifier does not test Blender, MCP connectivity, Rust compilation or visual quality." -ForegroundColor Yellow
