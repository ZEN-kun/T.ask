@echo off
title T.ask Backend Server (Host: 0.0.0.0 Port: 8000)
cd /d "%~dp0backend"
echo ====================================================
echo Starting T.ask Backend on 0.0.0.0:8000
echo Mobile hotspot/Wi-Fi devices can connect directly!
echo ====================================================
"C:\Users\hifzu\AppData\Local\Python\pythoncore-3.14-64\Scripts\uvicorn.exe" app.main:app --host 0.0.0.0 --port 8000 --reload
pause
