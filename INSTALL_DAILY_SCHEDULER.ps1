# One-Click Windows 11 Daily Task Scheduler Installer for DigiCrem Autonomous Promo Hub
# Run ONCE in PowerShell to schedule daily 9:00 AM automatic execution on your laptop.

$HubDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonExe = (Get-Command python).Source
$Action = New-ScheduledTaskAction -Execute $PythonExe -Argument "`"$HubDir\hub.py`" run-daily" -WorkingDirectory $HubDir
$Trigger = New-ScheduledTaskTrigger -Daily -At 9:00AM
$Settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries

Register-ScheduledTask -TaskName "DigiCrem_Daily_Promo_Hub" -Action $Action -Trigger $Trigger -Settings $Settings -Force | Out-Null
Write-Host "SUCCESS! 'DigiCrem_Daily_Promo_Hub' scheduled daily at 9:00 AM IST." -ForegroundColor Green
Write-Host "Running first execution right now..." -ForegroundColor Cyan
& $PythonExe "$HubDir\hub.py" run-daily
