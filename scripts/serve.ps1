<#
.SYNOPSIS
  Starts the AgriSage AI Service on this machine (no Docker).

.EXAMPLE
  .\scripts\serve.ps1 -Artifact artifacts\agrisage-rice-classifier-0.1.0
  .\scripts\serve.ps1 -Stub          # made-up answers, only to build the backend before a model exists

.NOTES
  The API key is read from the AI_API_KEY environment variable; set it in the shell, never in this file.
  The backend sends the same value in the X-Api-Key header (AiService:ApiKey).
#>
param(
    [string]$Artifact,
    [switch]$Stub,
    [int]$Port = 8001,
    [string]$ListenHost = '127.0.0.1'
)

$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)

if (-not $Artifact -and -not $Stub) {
    throw 'Give -Artifact <folder of an exported model>, or -Stub to run without one.'
}
if ($Artifact) {
    if (-not (Test-Path (Join-Path $Artifact 'manifest.json'))) { throw "$Artifact has no manifest.json" }
    $env:AI_ARTIFACT_DIR = (Resolve-Path $Artifact).Path
}
if ($Stub) { $env:AI_STUB = '1' }
if (-not $env:AI_API_KEY) { Write-Warning 'AI_API_KEY is not set: /v1/* is open to anyone who can reach this port.' }

$python = Join-Path '.venv' 'Scripts\python.exe'
if (-not (Test-Path $python)) { $python = 'python' }
& $python -m uvicorn agrisage_ai.service.main:app --host $ListenHost --port $Port
