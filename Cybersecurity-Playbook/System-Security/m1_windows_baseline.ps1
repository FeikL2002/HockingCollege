# m1_windows_baseline.ps1 - Milestone 1 access baseline for feik-windows (run in PowerShell as Administrator)
New-LocalGroup -Name "M1-Readers"; New-LocalGroup -Name "M1-Operators"
$pw = Read-Host -AsSecureString "Test password"
New-LocalUser -Name "m1reader" -Password $pw; New-LocalUser -Name "m1operator" -Password $pw; New-LocalUser -Name "m1retired" -Password $pw
Add-LocalGroupMember -Group "M1-Readers" -Member "m1reader","m1operator"; Add-LocalGroupMember -Group "M1-Operators" -Member "m1operator"; Add-LocalGroupMember -Group "Users" -Member "m1reader","m1operator","m1retired"
Disable-LocalUser -Name "m1retired"
New-Item -ItemType Directory C:\CourseLab\Published, C:\CourseLab\Working; Set-Content C:\CourseLab\Published\notice.txt "Team notice"
icacls C:\CourseLab\Published\ /inheritance:r /grant "Administrators:(OI)(CI)F" "SYSTEM:(OI)(CI)F" "M1-Readers:(OI)(CI)RX"
icacls C:\CourseLab\Working\ /inheritance:r /grant "Administrators:(OI)(CI)F" "SYSTEM:(OI)(CI)F" "M1-Operators:(OI)(CI)M"
whoami; hostname; Get-Date; icacls C:\CourseLab\Published; icacls C:\CourseLab\Working; Get-LocalUser m1*; Get-LocalGroupMember M1-Readers; Get-LocalGroupMember M1-Operators
