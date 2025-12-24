#!/usr/bin/env python3
"""
Скрипт для запуска системы планирования мероприятий ТПУ
"""

import os
import sys
import webbrowser
from app import app

def main():
    """Основная функция запуска"""
    print("=" * 60)
    print("Система планирования мероприятий ТПУ")
    print("=" * 60)
    
    # Проверяем зависимости
    try:
        import flask
        import pdfplumber
        import bs4
        import icalendar
        print("✅ Все зависимости установлены")
    except ImportError as e:
        print(f"❌ Ошибка: {e}")
        print("Установите зависимости: pip install -r requirements.txt")
        sys.exit(1)
    
    # Запускаем сервер
    print("\n🚀 Запуск сервера Flask...")
    print(f"📡 Адрес: http://localhost:8080")
    print("🛑 Для остановки нажмите Ctrl+C\n")
    
    # Автоматически открываем браузер (опционально)
    try:
        webbrowser.open('http://localhost:8080')
        print("🌐 Браузер открыт автоматически")
    except:
        pass
    
    # Запускаем Flask
    app.run(debug=True, host='0.0.0.0', port=8080, use_reloader=False)

if __name__ == '__main__':
    main()