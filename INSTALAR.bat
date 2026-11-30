@echo off
chcp 65001 >nul
echo ============================================
echo   MISTERIOS DO INDICO - INSTALACAO
echo ============================================
echo.
python --version
echo.
echo Removendo pygame antigo, se estiver instalado...
python -m pip uninstall -y pygame
echo.
echo Atualizando pip...
python -m pip install --upgrade pip
echo.
echo Instalando pygame-ce compativel com Python 3.14...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERRO: a instalacao falhou. Copie a mensagem acima.
    pause
    exit /b 1
)
echo.
echo Testando pygame...
python -c "import pygame; print('Pygame instalado:', pygame.version.ver)"
if errorlevel 1 (
    echo Falha ao importar pygame.
    pause
    exit /b 1
)
echo.
echo Instalacao concluida! Execute JOGAR.bat para abrir o jogo.
pause
