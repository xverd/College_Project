#!/usr/bin/env python3
"""
Веб-сервер для запуска сайта IT.Mockva локально
Запуск: python server.py
"""

import http.server
import socketserver
import socket
import os
import sys
from datetime import datetime

# Порт для веб-сервера
PORT = 8080

# Получаем IP-адреса компьютера
def get_local_ip():
    """Получить локальный IP-адрес"""
    try:
        # Создаем временный сокет для определения IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))  # Подключаемся к Google DNS
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

# Настраиваем обработчик для сервера
class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Кастомный обработчик HTTP запросов"""
    
    def do_GET(self):
        # Показываем информацию о запросе
        print(f"[{datetime.now().strftime('%H:%M:%S')}] GET {self.path} - {self.address_string()}")
        return http.server.SimpleHTTPRequestHandler.do_GET(self)
    
    def log_message(self, format, *args):
        # Отключаем стандартное логирование, чтобы не дублировать
        pass

def start_server():
    """Запуск веб-сервера"""
    # Меняем текущую директорию на директорию со скриптом
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Проверяем наличие index.html
    if not os.path.exists("index.html"):
        print("❌ Ошибка: файл index.html не найден в текущей директории!")
        print("Поместите файл index.html в ту же папку, что и server.py")
        return False
    
    # Получаем IP-адреса
    local_ip = get_local_ip()
    
    # Пробуем запустить сервер на указанном порту
    for port in range(PORT, PORT + 10):  # Пробуем 10 портов начиная с 8080
        try:
            with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
                print("\n" + "="*60)
                print("🚀 ВЕБ-СЕРВЕР IT.Mockva ЗАПУЩЕН!")
                print("="*60)
                print(f"\n📡 Доступные адреса:")
                print(f"   Локальный:  http://127.0.0.1:{port}")
                print(f"   Сетевой:    http://{local_ip}:{port}")
                print(f"\n📁 Корневая директория: {os.getcwd()}")
                print(f"🕒 Сервер запущен: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print("\n📋 Доступные файлы:")
                
                # Показываем список HTML файлов
                html_files = [f for f in os.listdir('.') if f.endswith('.html')]
                for html_file in html_files:
                    print(f"   • {html_file}")
                
                print("\n" + "-"*60)
                print("ℹ️  Инструкция:")
                print("   1. Откройте браузер")
                print("   2. Введите один из адресов выше")
                print("   3. Для остановки сервера нажмите Ctrl+C")
                print("-"*60 + "\n")
                
                print("📊 Журнал запросов:")
                print("-"*40)
                
                try:
                    httpd.serve_forever()
                except KeyboardInterrupt:
                    print("\n\n⏹️  Сервер остановлен пользователем")
                    return True
                    
        except OSError as e:
            if port == PORT + 9:
                print(f"\n❌ Не удалось запустить сервер ни на одном порту из диапазона {PORT}-{PORT+9}")
                print(f"   Ошибка: {e}")
                return False
            continue
    
    return True

if __name__ == "__main__":
    # Проверяем версию Python
    if sys.version_info < (3, 6):
        print("❌ Требуется Python 3.6 или выше!")
        sys.exit(1)
    
    print("🔧 Запуск веб-сервера IT.Mockva...")
    success = start_server()
    
    if not success:
        print("\n💡 Советы по устранению проблем:")
        print("   1. Проверьте, что порт 8080 не занят другим приложением")
        print("   2. Попробуйте закрыть другие веб-серверы")
        print("   3. Проверьте настройки брандмауэра")
        print("   4. Убедитесь, что index.html находится в той же папке")
        input("\nНажмите Enter для выхода...")
        sys.exit(1)