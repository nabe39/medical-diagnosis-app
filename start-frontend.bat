@echo off
echo ===============================================
echo   He Thong Chan Doan Benh Tim Mach
echo   Starting Frontend (React)...
echo ===============================================
echo.

cd frontend

echo Installing dependencies...
call npm install

echo.
echo Starting React app on http://localhost:3000
echo Browser will open automatically...
echo.
echo Press Ctrl+C to stop the app
echo.

call npm start
