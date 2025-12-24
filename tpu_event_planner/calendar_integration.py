from icalendar import Calendar, Event
from datetime import datetime, timedelta
import os

class CalendarIntegration:
    def __init__(self):
        pass
    
    def export_to_ical(self, events, filename=None):
        """Экспорт мероприятий в iCal формат"""
        if filename is None:
            filename = os.path.join(os.path.dirname(__file__), 'tpu_schedule.ics')
        
        cal = Calendar()
        cal.add('prodid', '-//TPU Event Planner//')
        cal.add('version', '2.0')
        
        for idx, event_data in enumerate(events):
            event = Event()
            event.add('summary', event_data['name'])
            event.add('description', event_data.get('description', ''))
            event.add('location', event_data.get('location', 'ТПУ'))
            
            # Генерируем уникальный ID
            event.add('uid', f"tpu-event-{idx}-{datetime.now().timestamp()}@tpu.ru")
            
            # Парсинг даты и времени
            start_datetime = self._parse_datetime(event_data['date'], event_data.get('time', '10:00'))
            event.add('dtstart', start_datetime)
            event.add('dtend', start_datetime + timedelta(hours=2))
            event.add('dtstamp', datetime.now())
            
            cal.add_component(event)
        
        with open(filename, 'wb') as f:
            f.write(cal.to_ical())
        return filename
    
    def _parse_datetime(self, date_str, time_str):
        """Парсинг даты и времени из строки"""
        try:
            # Пробуем разные форматы дат
            date_formats = ['%d.%m.%Y', '%Y-%m-%d', '%d/%m/%Y']
            time_formats = ['%H:%M', '%H.%M']
            
            parsed_date = None
            for fmt in date_formats:
                try:
                    parsed_date = datetime.strptime(date_str, fmt)
                    break
                except ValueError:
                    continue
            
            if parsed_date is None:
                parsed_date = datetime.now()
            
            # Парсим время
            parsed_time = datetime.strptime(time_str, time_formats[0])
            return datetime.combine(parsed_date.date(), parsed_time.time())
        except Exception as e:
            print(f"Ошибка парсинга даты {date_str} {time_str}: {e}")
            return datetime.now()