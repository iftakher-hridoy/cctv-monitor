@echo off
title CCTV Manager
cd /d "%~dp0"
set URL=https://hridoyhome.visualmonitoringsolutions.com
set TUNNEL=hridoyhomecctv

:menu
cls
echo ==========================================
echo            CCTV Server Manager
echo ==========================================
call :status
echo.
echo   [1] Start all - server, tunnel, browser
echo   [2] Stop all - server and tunnel
echo   [3] Restart all
echo   [4] Open website
echo   [0] Exit
echo.
set /p choice=Choose an option and press Enter: 

if "%choice%"=="1" goto do_start
if "%choice%"=="2" goto do_stop
if "%choice%"=="3" goto do_restart
if "%choice%"=="4" goto do_open
if "%choice%"=="0" exit
goto menu

:status
netstat -ano | findstr ":5000 " | findstr "LISTENING" >nul
if errorlevel 1 (echo   Server: STOPPED) else (echo   Server: RUNNING)
tasklist /FI "IMAGENAME eq cloudflared.exe" 2>nul | find /I "cloudflared.exe" >nul
if errorlevel 1 (echo   Tunnel: STOPPED) else (echo   Tunnel: RUNNING)
exit /b

:start_server
netstat -ano | findstr ":5000 " | findstr "LISTENING" >nul
if not errorlevel 1 (
  echo Server already running.
  exit /b
)
echo Server chalu hocche...
start "CCTV Server" cmd /k "cd /d "%~dp0" && python app.py"
timeout /t 4 >nul
exit /b

:start_tunnel
tasklist /FI "IMAGENAME eq cloudflared.exe" 2>nul | find /I "cloudflared.exe" >nul
if not errorlevel 1 (
  echo Tunnel already running.
  exit /b
)
echo Tunnel chalu hocche...
start "CCTV Tunnel" cmd /k "cd /d "%~dp0" && cloudflared tunnel --config "%~dp0cloudflared.yml" run %TUNNEL%"
timeout /t 5 >nul
exit /b

:do_start
call :start_server
call :start_tunnel
echo Browser khulchhe...
start "" %URL%
echo.
echo Sob chalu hoyeche.
pause
goto menu

:stop_all
echo Server ar tunnel bondho hocche...
taskkill /FI "WINDOWTITLE eq CCTV Server*" /T /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq CCTV Tunnel*" /T /F >nul 2>&1
taskkill /IM cloudflared.exe /F >nul 2>&1
taskkill /IM python.exe /F >nul 2>&1
timeout /t 2 >nul
exit /b

:do_stop
call :stop_all
echo Sob bondho hoyeche.
pause
goto menu

:do_restart
call :stop_all
call :start_server
call :start_tunnel
echo Restart hoyeche. Browser khulchhe...
start "" %URL%
pause
goto menu

:do_open
start "" %URL%
goto menu