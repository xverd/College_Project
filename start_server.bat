@echo off
chcp 65001 >nul
title Веб-сервер IT.Mockva
echo ========================================
echo   Запуск веб-сервера IT.Mockva
echo ========================================
echo.

:: Проверяем наличие Python
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Python не найден!
    echo Установите Python 3 с официального сайта:
    echo https://www.python.org/downloads/
    pause
    exit /b 1
)

:: Проверяем версию Python
python --version
echo.

:: Проверяем наличие index.html
if not exist "index.html" (
    echo ❌ Файл index.html не найден!
    echo Поместите файл index.html в ту же папку, что и этот скрипт.
    pause
    exit /b 1
)

:: Запускаем сервер
echo 🚀 Запуск веб-сервера...
echo.
python server.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ Ошибка при запуске сервера!
    pause
)