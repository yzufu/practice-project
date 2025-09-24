import os

def create_project_structure():
    folders = ['app', 'tests', 'scripts']
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        open(os.path.join(folder, '__init__.py'), 'a').close()
    
    # Создаем файлы в папке app
    app_files = ['main.py', 'models.py', 'database.py', 'routes.py', 'log_processor.py']
    for file in app_files:
        open(f'app/{file}', 'a').close()
    
    # Создаем файлы в папке tests
    test_files = ['test_api.py', 'test_log_processor.py']
    for file in test_files:
        open(f'tests/{file}', 'a').close()
    
    # Создаем файлы в папке scripts
    open('scripts/log_generator.py', 'a').close()
    
    # Создаем остальные файлы
    other_files = ['requirements.txt', 'Dockerfile', 'docker-compose.yml', 'README.md']
    for file in other_files:
        open(file, 'a').close()
    
    print("Структура проекта создана!")

if __name__ == "__main__":
    create_project_structure()