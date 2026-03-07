@echo off
echo Limpiando builds anteriores...
chcp 65001 > nul
rmdir /s /q build
rmdir /s /q dist

echo Compilando Utilidad Imagenes Py...
pyinstaller --noconfirm --onefile --windowed --name "Utilidad Imágenes Py" --icon "D:\Mis cosas\Utilidad Imágenes Py\Apps-image-viewer-icon_31781.ico" --add-data "ui;ui" --add-data "backend;backend" main.py

echo.
echo =======================================================
echo Compilacion terminada. Revisa la carpeta "dist"
echo =======================================================
pause
