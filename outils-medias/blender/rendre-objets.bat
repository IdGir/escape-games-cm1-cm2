@echo off
rem Rend les objets d'enigmes en PNG transparents (Blender sans fenetre).
rem Adapter BLENDER si l'installation est ailleurs.
set BLENDER="C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
if not exist %BLENDER% (
  echo Blender introuvable. Installer Blender depuis blender.org ou corriger le chemin dans ce fichier.
  pause
  exit /b 1
)
cd /d "%~dp0"
%BLENDER% -b -P rendre-objets.py -- --liste objets-exemple.json --sortie sortie-objets --moteur cycles --samples 24
pause
