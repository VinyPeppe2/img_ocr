@echo off
set VENV_DIR=venv

echo ==========================================================
echo  Iniciando Servidor Proxy OCR - Backend Seguro
echo ==========================================================
echo.

:: 1. Verifica e cria o ambiente virtual se nao existir
echo Verificando e criando ambiente virtual...
if not exist %VENV_DIR% (
    python -m venv %VENV_DIR%
    if errorlevel 1 (
        echo.
        echo ERRO FATAL: Nao foi possivel criar o ambiente virtual.
        echo Certifique-se de que o Python esta instalado e acessivel.
        pause
        exit /b 1
    )
)

:: 2. Ativa o ambiente virtual
echo Ativando ambiente virtual...
call %VENV_DIR%\Scripts\activate

:: 3. Instala as dependencias do requirements.txt
echo Instalando/Atualizando dependencias (pode demorar na primeira execucao)...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERRO: Nao foi possivel instalar as dependencias.
    pause
    exit /b 1
)

:: 4. Roda o servidor Flask
echo.
echo =========================================================
echo Servidor Flask rodando na porta 5000!
echo Para acessar na sua rede local, use o IP da sua maquina.
echo Pressione CTRL+C nesta janela para DESLIGAR o servidor.
echo =========================================================
echo.

python app.py

echo Servidor encerrado.
pause