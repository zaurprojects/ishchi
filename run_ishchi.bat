@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe -m ishchi.main >> data\log.txt 2>&1