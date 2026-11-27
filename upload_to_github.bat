@echo off
setlocal
cd /d "%~dp0"
echo ========================================================
echo        Automated GitHub Upload Helper
echo ========================================================
echo.
echo Make sure you have created an empty repository on GitHub first!
echo (Go to https://github.com/new and create it without README)
echo.
set /p REPO_URL="Enter your GitHub Repository URL (e.g. https://github.com/user/repo.git): "

if "%REPO_URL%"=="" (
    echo Error: Repository URL cannot be empty.
    pause
    exit /b
)

echo.
echo [1/4] Initializing Git...
git init

echo [2/4] Staging files...
git add .

echo [3/4] Creating initial commit...
git commit -m "Deploy Indian Stock Market Predictor"
git branch -M main

echo [4/4] Pushing to GitHub...
git remote remove origin 2>nul
git remote add origin %REPO_URL%
git push -u origin main

echo.
echo ========================================================
echo   Done! Check your repository on GitHub.
echo ========================================================
pause
