Make it vbs file using:
@'
 Set shell = CreateObject("WScript.Shell")
 shell.Run """C:\Users\marco\AppData\Local\Python\bin\pythonw.exe"" ""C:\Users\marco\Desktop\TIME.py""", 0, False
 '@ | Set-Content -Path "$env:USERPROFILE\Desktop\run_yigen_clock.vbs" -Encoding ASCII