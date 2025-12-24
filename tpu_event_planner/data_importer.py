import pdfplumber
from bs4 import BeautifulSoup
import requests
from datetime import datetime
import re

class DataImporter:
    def __init__(self):
        self.imported_events = []
    
    def import_from_pdf(self, file_path):
        """Импорт мероприятий из PDF файла"""
        events = []
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    events.extend(self._parse_pdf_text(text))
            return events
        except Exception as e:
            print(f"Ошибка импорта PDF: {e}")
            return []
    
    def import_from_html(self, url_or_html):
        """Импорт мероприятий из HTML"""
        events = []
        try:
            if url_or_html.startswith('http'):
                response = requests.get(url_or_html)
                soup = BeautifulSoup(response.content, 'html.parser')
            else:
                soup = BeautifulSoup(url_or_html, 'html.parser')
            
            events = self._parse_html_structure(soup)
            return events
        except Exception as e:
            print(f"Ошибка импорта HTML: {e}")
            return []
    
    def _parse_pdf_text(self, text):
        """Парсинг текста PDF для извлечения мероприятий"""
        events = []
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            date_pattern = r'(\d{2}\.\d{2}\.\d{4}|\d{4}-\d{2}-\d{2})'
            date_match = re.search(date_pattern, line)
            
            if date_match and i + 1 < len(lines):
                event_date = date_match.group(1)
                if i + 1 < len(lines):
                    event_name = lines[i + 1].strip()
                    events.append({
                        'name': event_name,
                        'date': event_date,
                        'time': '10:00',
                        'location': 'ТПУ',
                        'description': '',
                        'source': 'pdf'
                    })
        return events
    
    def _parse_html_structure(self, soup):
        """Парсинг HTML структуры для извлечения мероприятий"""
        events = []
        
        # Поиск в таблицах
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows[1:]:
                cols = row.find_all('td')
                if len(cols) >= 3:
                    event = {
                        'name': cols[0].get_text().strip(),
                        'date': cols[1].get_text().strip(),
                        'time': cols[2].get_text().strip() if len(cols) > 2 else '10:00',
                        'location': cols[3].get_text().strip() if len(cols) > 3 else 'ТПУ',
                        'description': '',
                        'source': 'html'
                    }
                    events.append(event)
        
        # Поиск в списках
        event_lists = soup.find_all(['ul', 'ol'])
        for event_list in event_lists:
            items = event_list.find_all('li')
            for item in items:
                text = item.get_text().strip()
                if any(keyword in text.lower() for keyword in ['конференция', 'семинар', 'лекция', 'мероприятие']):
                    events.append({
                        'name': text,
                        'date': datetime.now().strftime('%d.%m.%Y'),
                        'time': '10:00',
                        'location': 'ТПУ',
                        'description': '',
                        'source': 'html'
                    })
        
        return events