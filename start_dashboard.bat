@echo off
cd /d "%~dp0"
echo ============================================================
echo   Panel Web de Testing - Semana 2 (ejecucion REAL)
echo ============================================================
python server.py %*
if errorlevel 1 (
  echo.
  echo No se pudo iniciar el servidor. Compruebe Python 3.10+ y dependencias.
  pause
)
