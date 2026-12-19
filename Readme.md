Make it vbs file using:
@'
 Set shell = CreateObject("WScript.Shell")
 shell.Run """UR PYTHONW PATH"" ""UR PATH""", 0, False
 '@ | Set-Content -Path "$env:USERPROFILE\Desktop\run_yigen_clock.vbs" -Encoding ASCII
