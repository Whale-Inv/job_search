# Vacancy Parser - Парсер вакансий с HeadHunter

Проект для поиска, фильтрации и анализа вакансий с платформы HeadHunter через API.
## Возможности
- 🔍 **Поиск вакансий** по ключевым словам через API HeadHunter
- 💰 **Фильтрация по зарплате** - выбор вакансий в заданном диапазоне
- 🏷️ **Фильтрация по ключевым словам** в названии и требованиях
- 📊 **Сортировка** вакансий по уровню зарплаты
- 💾 **Сохранение** результатов в JSON формате
- 📈 **Топ-N вакансий** - вывод заданного количества лучших предложений

## Технологии

- **Python 3.8+**
- **requests** - для работы с API HeadHunter
- **pytest** - для тестирования
- **flake8** - для проверки стиля кода
- 
## Установка

1. Клонируйте репозиторий:
```bash
git clone <URL репозитория>
cd job_search
```
2. Установите зависимости:
```commandline
poetry install
```
##  Быстрый старт

### Базовое использование
```
from src.headhunter_api import HeadHunterAPI
from src.vacancy import Vacancy
from src.json_saver import JSONSaver
from src.utils import filter_vacancies, get_vacancies_by_salary, sort_vacancies, get_top_vacancies

# Поиск вакансий
hh_api = HeadHunterAPI()
vacancies_data = hh_api.get_vacancies("Python разработчик")

# Преобразование в объекты
vacancies = Vacancy.cast_to_object_list(vacancies_data)

# Фильтрация по ключевым словам
filtered = filter_vacancies(vacancies, ["python", "django"])

# Фильтрация по зарплате
by_salary = get_vacancies_by_salary(filtered, "100000-200000")

# Сортировка по зарплате
sorted_vacancies = sort_vacancies(by_salary)

# Получение топ-10 вакансий
top_vacancies = get_top_vacancies(sorted_vacancies, 10)

# Сохранение в файл
saver = JSONSaver()
for vacancy in top_vacancies:
    saver.add_vacancy(vacancy)
```
## Структура проекта
```
job_search/
├── data/                  # Данные (создается автоматически)
│   └── vacancies.json
├── src/                    # Исходный код
│   ├── __init__.py
│   ├── api_connect.py     # Класс API
│   ├── json_saver.py      # Сохранение в JSON
│   ├── utils.py           # Утилиты для работы с вакансиями
│   └── vacancy.py         # Класс Vacancy
├── tests/                 # Тесты
│   ├── __init__.py
│   ├── test_api_connect.py
│   ├── test_json_saver.py
│   ├── test_utils.py
│   └── test_vacancy.py
├── .coverage
├── .flake8               # Конфигурация линтера
├── .gitignore
├── main.py
├── poetry.lock
├── pyproject.toml  
└── README.md
```
## Тестирование
```
# Запуск всех тестов
pytest

# Запуск с детальным выводом
pytest -v

# Запуск конкретного тестового файла
pytest tests/test_vacancy.py -v

# Запуск с покрытием кода
pytest --cov=src
```
## Классы и функции
### HeadHunterAPI
* get_vacancies(keyword) - поиск вакансий по ключевому слову

* _load_vacancies(keyword) - внутренний метод загрузки данных

### Vacancy
* cast_to_object_list(vacancies_data) - создание объектов из JSON

* Магические методы сравнения (<, >, ==) по зарплате

### Валидация данных зарплаты

### JSONSaver
* add_vacancy(vacancy) - добавление вакансии в файл

* get_vacancy() - получение всех вакансий

* delete_vacancy(vacancy) - удаление вакансии

### Утилиты
* filter_vacancies(vacancies, filter_words) - фильтрация по словам

* get_vacancies_by_salary(vacancies, salary_range) - фильтрация по зарплате

* sort_vacancies(vacancies) - сортировка по зарплате

* get_top_vacancies(vacancies, top_n) - получение топ-N вакансий

* print_vacancies(vacancies) - вывод вакансий в консоль