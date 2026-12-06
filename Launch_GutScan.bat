@echo off
title GutScan Live Server & Cloudflare Mobile Tunnel
cd /d "%~dp0"
echo ========================================================
echo        GUTSCAN - SYSTEM STARTUP
echo ========================================================
echo.

:: 1. Check & Start Python Server on port 3000
netstat -ano | findstr :3000 | findstr LISTENING >nul
if %ERRORLEVEL% EQU 0 (
    echo [OK] Web Server is already active on port 3000.
) else (
    echo [*] Starting GutScan Node.js Backend & Web Server on port 3000...
    start "GutScan-Server" /min cmd /c "node server.js"
    ping 127.0.0.1 -n 3 >nul
)

:: 2. Check & Start Cloudflare Tunnel for Mobile
tasklist /fi "imagename eq cloudflared.exe" | findstr /i "cloudflared.exe" >nul
if %ERRORLEVEL% EQU 0 (
    echo [OK] Cloudflare Tunnel is already running.
) else (
    if exist "%~dp0cloudflared.exe" (
        echo [*] Launching Cloudflare Tunnel in separate window...
        start "GutScan-CloudflareTunnel" cmd /k ""%~dp0cloudflared.exe" tunnel --url http://localhost:3000"
    )
)

:: 3. Open browser on laptop
echo.
echo Opening GutScan in your default browser...
start http://localhost:3000/index.html

echo.
echo ========================================================
echo ACCESS LINKS:
echo  - Laptop Browser:  http://localhost:3000/
echo  - Direct App:      http://localhost:3000/#/app
echo  - Presentation:    http://localhost:3000/presentation.html
echo.
echo For Mobile:
echo  1. Look at the "GutScan-CloudflareTunnel" window for your
echo     https://....trycloudflare.com link.
echo  2. OR if your phone is on the same Wi-Fi/Hotspot, open:
echo     http://172.20.10.7:3000/
echo ========================================================
echo Press any key to exit this launcher (servers stay active).
pause >nul
