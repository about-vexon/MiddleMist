@echo off
cd /d "%~dp0"
py -3 tools\build_product_pages.py
if errorlevel 1 python tools\build_product_pages.py
if errorlevel 1 (echo. & echo Could not run Python 3. Install Python 3 and try again. & pause & exit /b 1)
echo Product pages, sitemap and robots.txt updated.
pause
