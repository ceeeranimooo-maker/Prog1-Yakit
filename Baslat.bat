@echo off
cd /d "%~dp0"
set "PY=%USERPROFILE%\AppData\Local\Python\pythoncore-3.12-64\python.exe"
if exist "%PY%" (
  "%PY%" main.py
) else (
  python main.py
)
pause
