@echo off
title Stop GutScan Server and Tunnel
echo ========================================================
echo Stopping GutScan servers and tunnels...
echo ========================================================
taskkill /F /IM cloudflared.exe 2>nul
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :3000 ^| findstr LISTENING') do taskkill /F /PID %%a 2>nul
echo.
echo All GutScan processes stopped cleanly.
timeout /t 3 >nul
