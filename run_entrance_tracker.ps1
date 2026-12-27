$ErrorActionPreference = 'Stop'
$folder = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $folder
Write-Host 'Entrance dates tracker: http://127.0.0.1:8765'
Write-Host 'Leave this window open while using the tracker. Press Ctrl+C to stop.'
python .\entrance_tracker_server.py
