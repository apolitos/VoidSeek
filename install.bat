@echo off
setlocal
title Instalador VoidSeek CLI

echo [1/3] Criando diretorio permanente...
set "TARGET_DIR=%USERPROFILE%\.voidseek"
if not exist "%TARGET_DIR%" mkdir "%TARGET_DIR%"

echo [2/3] Copiando arquivos e instalando dependencias...
copy /Y "terminal.py" "%TARGET_DIR%\" >nul
pip install SpeechRecognition ddgs colorama psutil pyaudio >nul

:: Cria o arquivo executavel nativo
echo @echo off > "%TARGET_DIR%\voidseek.bat"
echo python "%TARGET_DIR%\terminal.py" %%* >> "%TARGET_DIR%\voidseek.bat"

echo [3/3] Registrando comando no sistema (PATH)...
setx PATH "%TARGET_DIR%;%PATH%" >nul

echo.
echo ======================================================
echo   INSTALACAO CONCLUIDA COM SUCESSO!
echo   Reinicie seu terminal e digite 'voidseek'
echo ======================================================
pause