@echo off
echo ============================================
echo QUICK DATABASE FIX
echo ============================================
echo.

echo Deleting corrupted database...
if exist database rmdir /s /q database
if exist __pycache__ rmdir /s /q __pycache__

echo.
echo ============================================
echo FIX COMPLETE!
echo ============================================
echo.
echo Now run: python app.py
echo.
pause
