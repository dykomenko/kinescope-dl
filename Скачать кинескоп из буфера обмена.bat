@echo off
chcp 65001 >nul
title Kinescope Downloader

REM === Путь к основному скрипту ===
set "SCRIPT_PATH=C:\Portable\ffmpeg\kinescope-dl-0.2.2\kinescope-dl.py"

REM === Пути к mp4decrypt и ffmpeg ===
set "MP4DECRYPT=C:\Portable\ffmpeg\mp4decrypt\bin\mp4decrypt.exe"
set "FFMPEG=C:\Portable\ffmpeg\ffmpeg.exe"

REM === Считываем ссылку из буфера обмена (через PowerShell) ===
for /f "usebackq tokens=* delims=" %%A in (`powershell -NoProfile -Command "Get-Clipboard"`) do set "LINK=%%A"

if "%LINK%"=="" (
    echo ❌ Буфер обмена пуст. Скопируй ссылку на kinescope.io и запусти снова.
    pause
    exit /b
)

echo ✅ Ссылка из буфера обмена:
echo %LINK%
echo.

REM === Запрашиваем имя файла ===
set /p FILENAME=Введите имя файла (без .mp4): 
if "%FILENAME%"=="" set "FILENAME=video"

REM === Запуск Python-скрипта ===
echo.
echo 🚀 Запуск загрузки...
echo.

python "%SCRIPT_PATH%" ^
 -r "https://instarding-school.com/course/11086/305832#1" ^
 "%LINK%" "%FILENAME%.mp4" ^
 --mp4decrypt-path "%MP4DECRYPT%" ^
 --ffmpeg-path "%FFMPEG%"

echo.
echo ✅ Готово!
pause
