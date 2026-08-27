@echo off
REM Construye BioBoard.exe a partir de app.py + BioBoard.html
REM Ejecutar este archivo con doble clic (en la misma carpeta que app.py
REM y BioBoard.html) desde una ventana con Python instalado en Windows.

echo ==============================
echo   Instalando dependencias...
echo ==============================
python -m pip install --upgrade pip
python -m pip install pywebview pythonnet pyinstaller

echo.
echo ==============================
echo   Generando BioBoard.exe...
echo ==============================
python -m PyInstaller --onefile --windowed --name BioBoard --icon "BioBoard.ico" --add-data "BioBoard.html;." --add-data "BioBoard.ico;." app.py

echo.
echo ==============================
echo   Listo. Revisa la carpeta dist\
echo ==============================
pause
