@echo off
REM Render Deployment Pre-Check Script (Windows)
REM Verifies everything is ready before deploying to Render

setlocal enabledelayedexpansion
cls
echo.
echo Pre-Check Complete^!
echo.
echo Checking deployment readiness...
echo.

REM Check 1: .renderignore exists
echo Checking .renderignore...
if exist .renderignore (
    echo   [OK] .renderignore found
) else (
    echo   [ERROR] .renderignore not found!
    goto error
)
echo.

REM Check 2: render.yaml exists
echo Checking render.yaml...
if exist render.yaml (
    echo   [OK] render.yaml found
) else (
    echo   [ERROR] render.yaml not found!
    goto error
)
echo.

REM Check 3: Dockerfiles
echo Checking Dockerfiles...
if exist frontend\Dockerfile.render (
    echo   [OK] frontend\Dockerfile.render found
) else (
    echo   [WARNING] frontend\Dockerfile.render not found
)

if exist backend\Dockerfile.render (
    echo   [OK] backend\Dockerfile.render found
) else (
    echo   [WARNING] backend\Dockerfile.render not found
)
echo.

REM Check 4: package.json files
echo Checking package.json files...
if exist frontend\package.json (
    echo   [OK] frontend\package.json found
) else (
    echo   [ERROR] frontend\package.json not found!
    goto error
)

if exist backend\package.json (
    echo   [OK] backend\package.json found
) else (
    echo   [ERROR] backend\package.json not found!
    goto error
)
echo.

REM Check 5: Deployment scripts
echo Checking deployment scripts...
if exist scripts\cleanup-render.bat (
    echo   [OK] scripts\cleanup-render.bat found
)

if exist scripts\cleanup-render.sh (
    echo   [OK] scripts\cleanup-render.sh found
)
echo.

REM Check 6: Git
echo Checking Git...
git rev-parse --git-dir >nul 2>&1
if !errorlevel! equ 0 (
    echo   [OK] Git repository found
) else (
    echo   [ERROR] Not a Git repository!
    goto error
)
echo.

REM Check 7: Environment files
echo Checking environment setup...
if exist frontend\.env.example (
    echo   [OK] frontend\.env.example found
) else (
    echo   [WARNING] frontend\.env.example not found
)

if exist .env.example (
    echo   [OK] .env.example found
) else (
    echo   [WARNING] .env.example not found
)
echo.

REM Success
echo ========================================
echo Pre-Check Complete!
echo ========================================
echo.
echo Next steps:
echo   1. Run cleanup if needed:
echo      scripts\cleanup-render.bat
echo.
echo   2. Commit changes:
echo      git add .
echo      git commit -m "Organize project structure"
echo.
echo   3. Push to GitHub:
echo      git push origin main
echo.
echo   4. Deploy on Render:
echo      - Go to render.com
echo      - Create new Web Service
echo      - Connect repository
echo      - Set environment variables
echo      - Deploy!
echo.
echo For detailed guide, see: docs\RENDER_DEPLOYMENT_QUICK_START.md
echo.
pause
goto exit

:error
echo ERROR: Pre-check failed! Please fix issues above.
pause
exit /b 1

:exit
endlocal
