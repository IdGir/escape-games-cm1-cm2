@echo off
chcp 65001 >nul
REM Fabrique de nuit des medias (lancee par le Planificateur de taches). Ne rien changer ici.
cd /d "%~dp0\..\.."
set PY=python
python --version >nul 2>&1 || set PY=py
set PYTHONIOENCODING=utf-8
%PY% outils-medias\nuit\nuit-medias.py %* >> outils-medias\nuit\sortie-console.txt 2>&1
REM Relais Colab Pro L4 (Wan 2.2) : videos pretes a tourner, tous jeux, 8 au plus ; ne fait rien si le GPU est pris ou le solde trop bas.
%PY% outils-medias\nuit\colab-videos.py --tous --max-videos 8 --solde-min 5 >> outils-medias\nuit\sortie-console.txt 2>&1
