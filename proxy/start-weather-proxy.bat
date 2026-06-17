@echo off
setlocal
cd /d "%~dp0"
echo Starting Sol Obscura weather proxy...
echo Endpoint: http://127.0.0.1:8787/weather
python weather-proxy.py
