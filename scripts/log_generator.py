import random
from datetime import datetime, timedelta

def generate_sample_logs(filename, num_entries=1000):
    """Генератор тестовых логов"""
    ips = [f"192.168.1.{i}" for i in range(1, 51)]
    methods = ['GET', 'POST', 'PUT', 'DELETE']
    urls = ['/api/users', '/api/notes', '/api/login', '/static/css/style.css']
    status_codes = [200, 201, 400, 404, 500]
    
    with open(filename, 'w') as f:
        base_time = datetime.now() - timedelta(hours=24)
        
        for i in range(num_entries):
            ip = random.choice(ips)
            method = random.choice(methods)
            url = random.choice(urls)
            status = random.choice(status_codes)
            size = random.randint(100, 5000)
            
            # Создание временной метки
            time_offset = random.randint(0, 86400)
            log_time = base_time + timedelta(seconds=time_offset)
            timestamp = log_time.strftime('%d/%b/%Y:%H:%M:%S +0000')
            
            log_line = f'{ip} - - [{timestamp}] "{method} {url} HTTP/1.1" {status} {size}\n'
            f.write(log_line)
    
    print(f"Сгенерировано {num_entries} лог-записей в {filename}")

if __name__ == "__main__":
    generate_sample_logs('sample.log')