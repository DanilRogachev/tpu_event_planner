# example_manual_events.py
# Скрипт для быстрого добавления тестовых мероприятий

import requests
import json

BASE_URL = "http://localhost:8080"

def add_test_events():
    """Добавление тестовых мероприятий"""
    test_events = [
        {
            "name": "Открытая лекция 'Введение в машинное обучение'",
            "date": "15.11.2024",
            "time": "14:00",
            "location": "Корпус №10, ауд. 201",
            "description": "Базовые концепции машинного обучения для начинающих",
            "category": "Образовательная"
        },
        {
            "name": "Хакатон 'Цифровые решения для ТПУ'",
            "date": "17.11.2024",
            "time": "09:00",
            "location": "IT-центр, коворкинг",
            "description": "24-часовой марафон по разработке цифровых решений",
            "category": "Научная"
        },
        {
            "name": "Турнир по настольному теннису",
            "date": "19.11.2024",
            "time": "16:30",
            "location": "Спортзал №2",
            "description": "Соревнования среди студентов и преподавателей",
            "category": "Спортивная"
        },
        {
            "name": "Концерт джаз-банда ТПУ",
            "date": "21.11.2024",
            "time": "18:00",
            "location": "Актовый зал главного корпуса",
            "description": "Ежегодный осенний концерт студенческого джаз-оркестра",
            "category": "Культурная"
        },
        {
            "name": "Встреча с HR-специалистами",
            "date": "24.11.2024",
            "time": "11:00",
            "location": "Центр карьеры, конференц-зал",
            "description": "Подготовка к трудоустройству и собеседованиям",
            "category": "Образовательная"
        }
    ]
    
    added_count = 0
    
    for event in test_events:
        try:
            response = requests.post(
                f"{BASE_URL}/events/add",
                json=event,
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                print(f"✅ Добавлено: {event['name']}")
                added_count += 1
            else:
                print(f"❌ Ошибка: {response.json().get('error', 'Unknown error')}")
        except Exception as e:
            print(f"❌ Ошибка подключения: {e}")
            break
    
    print(f"\n📊 Итого добавлено: {added_count} мероприятий")
    print(f"🌐 Проверьте по адресу: {BASE_URL}")

if __name__ == "__main__":
    print("Добавление тестовых мероприятий...")
    add_test_events()