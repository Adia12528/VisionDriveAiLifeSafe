@echo off
REM Render Deployment Optimization Script (Windows)
REM Reduces project size before deployment

echo Cleaning up for Render deployment...

REM Remove node_modules
echo Removing node_modules...
if exist node_modules rmdir /s /q node_modules
if exist frontend\node_modules rmdir /s /q frontend\node_modules
if exist backend\node_modules rmdir /s /q backend\node_modules

REM Remove build artifacts
echo Removing build artifacts...
if exist frontend\build rmdir /s /q frontend\build
if exist backend\build rmdir /s /q backend\build
if exist dist rmdir /s /q dist
if exist coverage rmdir /s /q coverage
if exist .next rmdir /s /q .next
if exist .turbo rmdir /s /q .turbo

REM Remove Cache files
echo Removing cache files...
if exist .cache rmdir /s /q .cache
if exist .parcel-cache rmdir /s /q .parcel-cache
if exist frontend\.cache rmdir /s /q frontend\.cache
if exist frontend\.parcel-cache rmdir /s /q frontend\.parcel-cache
if exist backend\.cache rmdir /s /q backend\.cache

REM Remove log files
del /s /q npm-debug.log* 2>nul
del /s /q yarn-debug.log* 2>nul
del /s /q yarn-error.log* 2>nul

REM Remove lock files (keeps package.json, regenerate at deploy)
echo Removing lock files...
if exist package-lock.json del package-lock.json
if exist frontend\package-lock.json del frontend\package-lock.json
if exist backend\package-lock.json del backend\package-lock.json

REM Remove test/docs
echo Removing test and documentation files...
if exist coverage rmdir /s /q coverage
if exist __tests__ rmdir /s /q __tests__
if exist cypress rmdir /s /q cypress
if exist e2e rmdir /s /q e2e
if exist docs rmdir /s /q docs
if exist examples rmdir /s /q examples

REM Remove IDE/config files
echo Removing IDE configuration files...
if exist .vscode rmdir /s /q .vscode
if exist .idea rmdir /s /q .idea
if exist .vercel rmdir /s /q .vercel
if exist .netlify rmdir /s /q .netlify

echo.
echo Cleanup complete!
echo Ready for Render deployment!
pause
