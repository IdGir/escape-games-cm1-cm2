@echo off
rem Compile Escape-Games.exe a la racine du projet (Windows .NET 4.x)
setlocal
cd /d "%~dp0"
set "CSC=%SystemRoot%\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
if not exist "%CSC%" set "CSC=%SystemRoot%\Microsoft.NET\Framework\v4.0.30319\csc.exe"
if not exist "%CSC%" (
    echo [ERREUR] Compilateur .NET introuvable : "%CSC%"
    pause
    exit /b 1
)
"%CSC%" /nologo /target:winexe /optimize+ /win32icon:"icone.ico" /out:"..\Escape-Games.exe" /r:System.Windows.Forms.dll /r:System.Drawing.dll "Lanceur.cs"
if errorlevel 1 (
    echo [ERREUR] Echec de compilation.
    pause
    exit /b 1
)
echo [OK] Escape-Games.exe cree a la racine du projet.
