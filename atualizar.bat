@echo off
cd /c "%~dp0"

echo. 
echo === Salvando alteracoes do SCE ===
git add .

git diff --cached --quiet
if %errorlevel%==0 (
    echo Nenhuma alteracao nova para salvar.
    pause
    exit /b 0
)

git commit -m "Atualizacao do SCE"
if errorlevel 1 (
    echo erro ao criar commit.
    pause
    exit /b 1
)

git push
if errorlevel 1 (
    echo Erro ao enviar para o Github.
    pause
    exit /b 1
)

echo.
echo Projeto atualizado no Github com sucesso!
pause