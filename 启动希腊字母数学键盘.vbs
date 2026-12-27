Set fso = CreateObject("Scripting.FileSystemObject")
folder = fso.GetParentFolderName(WScript.ScriptFullName)
Set sh = CreateObject("WScript.Shell")
pythonw = "D:\Anaconda\pythonw.exe"
If Not fso.FileExists(pythonw) Then
  pythonw = "pythonw.exe"
End If
sh.Run """" & pythonw & """ """ & folder & "\greek_keyboard.py""", 0, False
