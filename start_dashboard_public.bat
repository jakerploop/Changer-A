@echo off
cd /d "%~dp0"
if "%TESTING_DASHBOARD_TOKEN%"=="" (
  echo Para exponer el panel fuera de localhost debe definir primero un token seguro:
  echo   set TESTING_DASHBOARD_TOKEN=un-token-de-al-menos-12-caracteres
  echo Luego vuelva a ejecutar este archivo.
  pause
  exit /b 2
)
if "%PORT%"=="" set PORT=8765
echo Iniciando panel en 0.0.0.0:%PORT% con autenticacion por token...
python server.py --host 0.0.0.0 --port %PORT%
if errorlevel 1 pause
