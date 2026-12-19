@'
Set WshShell = CreateObject("WScript.Shell")
WshShell.Run Chr(34) & "UR PYTHONW PATH" & Chr(34) & " " & Chr(34) & "UR PATH" & Chr(34), 0, False
'@ | Set-Content -Path "$env:USERPROFILE\Desktop\run_yigen_clock.vbs" -Encoding ASCII
too make it usable without annoying terminal screen.
this is really last version 1.0 I will not update it.
