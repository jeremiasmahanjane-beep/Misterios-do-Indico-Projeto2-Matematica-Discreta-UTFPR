@echo off
chcp 65001 >nul
cd /d "%~dp0"
python main.py
if errorlevel 1 (
    echo.
    echo O jogo terminou com um erro. Copie a mensagem acima.
    pause
)
