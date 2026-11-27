@echo off
cd /d "%~dp0"
echo ===================================================
echo Starting Indian Stock Market Predictor Dashboard...
echo ===================================================
call .venv\Scripts\activate.bat
streamlit run app.py
pause
