@echo off
echo ========================================
echo  Conversor PDF a Word - Builder
echo ========================================
echo.
echo Instalando dependencias...
pip install pyinstaller pdf2docx
echo.
echo Generando ejecutable...
pyinstaller --onefile --windowed --name "ConversorPDFaWord" --add-data "model.py;." --add-data "view.py;." --add-data "controller.py;." conversor_pdf_word_gui.py
echo.
echo ========================================
echo  EJECUTABLE CREADO EN: dist\
echo ========================================
pause
