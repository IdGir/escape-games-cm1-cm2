@echo off
chcp 65001 >nul
cd /d "E:\IDRISS\PROJET ESCAPE GAMES"
echo ============================================================
echo   Rattrapage des videos en retard (Colab Pro L4 - Wan 2.2)
echo   Chaque video est telechargee et importee des qu'elle est prete.
echo   Fermer la fenetre interrompt proprement ; relancer reprend ou ca s'est arrete.
echo ============================================================
echo.
set MAX_VIDEOS=10
if not "%~1"=="" set MAX_VIDEOS=%~1
python outils-medias\nuit\colab-videos.py --tous --max-videos %MAX_VIDEOS%
echo.
echo Termine. Appuyez sur une touche pour fermer.
pause >nul
