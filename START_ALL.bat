@echo off
echo ===============================================
echo   KHOI DONG HE THONG CHAN DOAN BENH
echo ===============================================
echo.
echo Dang khoi dong Backend va Frontend...
echo.
echo Luu y: 
echo - MongoDB phai dang chay
echo - Doi vai giay de cac service khoi dong
echo.
pause

start "Backend Server" cmd /k "cd /d "%~dp0" && start-backend.bat"
timeout /t 3 /nobreak > nul
start "Frontend React" cmd /k "cd /d "%~dp0" && start-frontend.bat"

echo.
echo ===============================================
echo   Da mo 2 cua so terminal:
echo   1. Backend: http://localhost:5000
echo   2. Frontend: http://localhost:3000
echo ===============================================
echo.
echo Trinh duyet se tu dong mo trong vai giay...
echo Nhan phim bat ky de thoat...
pause > nul
