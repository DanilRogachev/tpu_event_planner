from flask import Flask, render_template, request, jsonify, send_file
from data_importer import DataImporter
from calendar_integration import CalendarIntegration
import os
import sys

# Добавляем текущую директорию в путь
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
data_importer = DataImporter()
calendar_integration = CalendarIntegration()

# Хранилище мероприятий
events_storage = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/import', methods=['POST'])
def import_events():
    source_type = request.form.get('source_type')
    source_data = request.form.get('source_data')
    
    if source_type == 'pdf':
        events = data_importer.import_from_pdf(source_data)
    elif source_type == 'html':
        events = data_porter.import_from_html(source_data)
    else:
        return jsonify({'error': 'Неизвестный тип источника'})
    
    events_storage.extend(events)
    return jsonify({'events': events, 'total': len(events_storage)})

@app.route('/import/html_direct', methods=['POST'])
def import_html_direct():
    """Прямой импорт HTML контента"""
    html_content = request.json.get('html_content')
    events = data_importer.import_from_html(html_content)
    events_storage.extend(events)
    return jsonify({'events': events, 'total': len(events_storage)})

@app.route('/events')
def get_events():
    return jsonify({'events': events_storage})

@app.route('/export/ical')
def export_ical():
    """Экспорт в iCal формат"""
    filename = calendar_integration.export_to_ical(events_storage)
    return send_file(filename, as_attachment=True, download_name='tpu_events.ics')

@app.route('/events/clear', methods=['POST'])
def clear_events():
    """Очистка всех мероприятий"""
    global events_storage
    count = len(events_storage)
    events_storage = []
    return jsonify({'message': f'Все мероприятия очищены ({count} удалено)'})


@app.route('/events/add', methods=['POST'])
def add_event():
    """Добавление мероприятия вручную"""
    try:
        event_data = request.json

        # Проверяем обязательные поля
        required_fields = ['name', 'date', 'time']
        for field in required_fields:
            if field not in event_data:
                return jsonify({'error': f'Отсутствует поле: {field}'}), 400

        # Создаем объект мероприятия
        new_event = {
            'name': event_data['name'],
            'date': event_data['date'],
            'time': event_data['time'],
            'location': event_data.get('location', 'ТПУ'),
            'description': event_data.get('description', ''),
            'category': event_data.get('category', 'Общее'),
            'source': 'manual'  # Метка ручного ввода
        }

        # Добавляем ID для удобства
        new_event['id'] = len(events_storage) + 1

        events_storage.append(new_event)

        return jsonify({
            'message': 'Мероприятие добавлено',
            'event': new_event,
            'total': len(events_storage)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/events/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    """Удаление мероприятия по ID"""
    try:
        global events_storage
        original_length = len(events_storage)

        # Фильтруем мероприятия, исключая удаляемое
        events_storage = [e for e in events_storage if e.get('id') != event_id]

        if len(events_storage) < original_length:
            return jsonify({
                'message': 'Мероприятие удалено',
                'deleted_id': event_id,
                'remaining': len(events_storage)
            })
        else:
            return jsonify({'error': 'Мероприятие не найдено'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Запуск на порту 8080 для избежания конфликтов
    app.run(debug=True, host='0.0.0.0', port=8080)