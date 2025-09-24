import re
from datetime import datetime
from collections import defaultdict, Counter
import json

class LogProcessor:
    def __init__(self):
        self.log_pattern = re.compile(
            r'(?P<ip>\d+\.\d+\.\d+\.\d+) - - \[(?P<timestamp>[^\]]+)\] '
            r'"(?P<method>\w+) (?P<url>[^\s"]*) HTTP/\d\.\d" '
            r'(?P<status>\d{3}) (?P<size>\d+)'
        )
    
    def parse_log_file(self, file_path):
        """Парсинг лог-файла с оптимизацией через генераторы"""
        parsed_logs = []
        
        with open(file_path, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                match = self.log_pattern.match(line.strip())
                if match:
                    log_data = match.groupdict()
                    log_data['line_number'] = line_num
                    parsed_logs.append(log_data)
        
        return parsed_logs
    
    def analyze_logs(self, logs):
        """Анализ логов с использованием эффективных структур данных"""
        analysis = {
            'total_requests': len(logs),
            'status_codes': Counter(),
            'methods': Counter(),
            'top_ips': Counter(),
            'hourly_activity': defaultdict(int)
        }
        
        # Оптимизированный анализ через один проход
        for log in logs:
            analysis['status_codes'][log['status']] += 1
            analysis['methods'][log['method']] += 1
            analysis['top_ips'][log['ip']] += 1
            
            # Анализ по часам
            try:
                timestamp = datetime.strptime(log['timestamp'].split()[0], '%d/%b/%Y:%H:%M:%S')
                analysis['hourly_activity'][timestamp.hour] += 1
            except ValueError:
                continue
        
        analysis['top_ips'] = dict(analysis['top_ips'].most_common(10))
        return analysis
    
    def find_suspicious_activity(self, logs, threshold=10):
        """Поиск подозрительной активности"""
        ip_activity = defaultdict(list)
        
        for log in logs:
            ip_activity[log['ip']].append(log)
        
        suspicious = {}
        for ip, requests in ip_activity.items():
            if len(requests) > threshold:
                status_codes = Counter(req['status'] for req in requests)
                suspicious[ip] = {
                    'request_count': len(requests),
                    'status_codes': dict(status_codes),
                    'last_requests': requests[-5:]  # Последние 5 запросов
                }
        
        return suspicious

def process_logs():
    """Основная функция обработки логов"""
    processor = LogProcessor()
    
    # Генерация тестовых логов
    from scripts.log_generator import generate_sample_logs
    generate_sample_logs('sample.log')
    
    # Парсинг и анализ
    logs = processor.parse_log_file('sample.log')
    analysis = processor.analyze_logs(logs)
    suspicious = processor.find_suspicious_activity(logs)
    
    print("=== Анализ логов ===")
    print(f"Всего запросов: {analysis['total_requests']}")
    print(f"Статус коды: {dict(analysis['status_codes'])}")
    print(f"Методы: {dict(analysis['methods'])}")
    print(f"Подозрительная активность: {len(suspicious)} IP-адресов")
    
    return analysis, suspicious

if __name__ == "__main__":
    process_logs()