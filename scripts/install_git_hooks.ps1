$repoRoot = Resolve-Path "$PSScriptRoot\.."
$hookPath = Join-Path $repoRoot ".git\hooks"
$postCommit = Join-Path $hookPath "post-commit"

if (-not (Test-Path $hookPath)) {
    Write-Error "Hooks directory not found: $hookPath"
    exit 1
}

$scriptPath = Join-Path $repoRoot "scripts\git_commit_trigger.py"
if (-not (Test-Path $scriptPath)) {
    Write-Error "Trigger script not found: $scriptPath"
    exit 1
}

$hookContent = @'
#!/usr/bin/env bash
scriptPath="{SCRIPT_PATH}"

if command -v python >/dev/null 2>&1; then
  pythonPath=python
elif command -v python3 >/dev/null 2>&1; then
  pythonPath=python3
else
  echo "Python not found in PATH"
  exit 1
fi

"$pythonPath" "$scriptPath"
'@

$hookContent = $hookContent -replace "{SCRIPT_PATH}", $scriptPath
Set-Content -Path $postCommit -Value $hookContent -Force
Write-Host "Installed post-commit hook at $postCommit"
