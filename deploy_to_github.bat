@echo off
echo ========================================
echo   Deploiement sur GitHub
echo   Web Scanner Pro - Abdel ATIA
echo ========================================
echo.

REM Initialiser le repo git si necessaire
if not exist .git (
    echo Initialisation du repository Git...
    git init
    echo.
)

REM Ajouter tous les fichiers
echo Ajout des fichiers...
git add .
echo.

REM Commit
echo Commit des changements...
git commit -m "Initial commit - Web Scanner Pro by Abdel ATIA"
echo.

REM Ajouter le remote (modifiez si necessaire)
git remote remove origin 2>nul
git remote add origin https://github.com/Abdeltoto/webscanner-.git
echo.

REM Renommer la branche en main
git branch -M main
echo.

REM Push vers GitHub
echo Push vers GitHub...
git push -u origin main
echo.

echo ========================================
echo   Deploiement termine !
echo ========================================
pause

