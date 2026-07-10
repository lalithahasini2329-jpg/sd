@echo off
echo.
echo ================================================
echo   SRI DATTA BOUTIQUE - COMPLETE FIX
echo ================================================
echo.

echo [1/3] Deleting corrupted database...
if exist database rmdir /s /q database
if exist __pycache__ rmdir /s /q __pycache__
echo Done!
echo.

echo [2/3] Starting server (will create fresh database)...
echo.
python app.py

pause
