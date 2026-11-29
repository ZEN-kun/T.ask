@echo off
title T.ask Mobile App (Running on Laptop / Chrome)
cd /d "%~dp0mobile"
echo =======================================================
echo Starting T.ask App on Laptop via Google Chrome
echo Connected to Live Cloud: https://t-ask.onrender.com/api
echo =======================================================
"..\flutter\bin\flutter.bat" run -d chrome
pause
