@echo off
echo ============================================
echo FIXING DATABASE ERROR NOW
echo ============================================
echo.

echo Step 1: Deleting corrupted database...
if exist database rmdir /s /q database
if exist __pycache__ rmdir /s /q __pycache__
echo Done!
echo.

echo Step 2: Database will be created when you run app.py
echo.

echo ============================================
echo FIX COMPLETE!
echo ============================================
echo.
echo Now run: python app.py
echo.
pause
