#!/bin/bash

echo "========================================"
echo "  Запуск веб-сервера IT.Mockva"
echo "========================================"
echo ""

# Проверяем наличие Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 не найден!"
    echo "Установите Python 3:"
    echo "  Ubuntu/Debian: sudo apt install python3"
    echo "  MacOS: brew install python3"
    echo "  или скачайте с https://www.python.org/downloads/"
    exit 1
fi

# Проверяем версию Python
python3 --version
echo ""

# Проверяем наличие index.html
if [ ! -f "index.html" ]; then
    echo "❌ Файл index.html не найден!"
    echo "Поместите файл index.html в ту же папку, что и этот скрипт."
    exit 1
fi

# Даем права на выполнение server.py
chmod +x server.py 2>/dev/null

# Запускаем сервер
echo "🚀 Запуск веб-сервера..."
echo ""
python3 server.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Ошибка при запуске сервера!"
    exit 1
fi