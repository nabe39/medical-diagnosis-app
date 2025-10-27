@echo off
echo ===============================================
echo   He Thong Chan Doan Benh Tim Mach
echo   Starting Backend Server...
echo ===============================================
echo.

cd backend

echo Installing dependencies...
call npm install

echo.
echo Starting server on http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

call npm start
