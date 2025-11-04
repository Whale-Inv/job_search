import json
import os
import tempfile
from unittest.mock import Mock, patch

import pytest

from src.json_saver import AbstractSaver, JSONSaver


class TestAbstractSaver:
    """Тесты для абстрактного класса AbstractSaver"""

    def test_abstract_class_cannot_be_instantiated(self):
        """Проверка, что нельзя создать экземпляр абстрактного класса"""
        with pytest.raises(TypeError):
            AbstractSaver()

    def test_abstract_methods_exist(self):
        """Проверка наличия абстрактных методов"""
        assert hasattr(AbstractSaver, "add_vacancy")
        assert hasattr(AbstractSaver, "get_vacancy")
        assert hasattr(AbstractSaver, "delete_vacancy")
        assert AbstractSaver.add_vacancy.__isabstractmethod__
        assert AbstractSaver.get_vacancy.__isabstractmethod__
        assert AbstractSaver.delete_vacancy.__isabstractmethod__


class TestJSONSaver:
    """Тесты для класса JSONSaver"""

    @pytest.fixture
    def temp_file(self):
        """Фикстура для создания временного файла"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("[]")
            temp_path = f.name
        yield temp_path
        # Очистка после теста
        if os.path.exists(temp_path):
            os.unlink(temp_path)

    @pytest.fixture
    def mock_vacancy(self):
        """Фикстура для создания mock-вакансии"""
        vacancy = Mock()
        vacancy.name = "Python Developer"
        vacancy.link = "https://hh.ru/vacancy/123"
        vacancy.salary = 150000
        vacancy.requirement = "Опыт работы с Python 3+"
        return vacancy

    @pytest.fixture
    def json_saver(self, temp_file):
        """Фикстура для создания экземпляра JSONSaver с временным файлом"""
        return JSONSaver(temp_file)

    def test_initialization(self, temp_file):
        """Тест инициализации JSONSaver"""
        saver = JSONSaver(temp_file)
        assert saver.file_path == temp_file

    def test_initialization_creates_directory(self, tmp_path):
        """Тест создания директории при инициализации"""
        file_path = tmp_path / "nonexistent_dir" / "vacancies.json"
        saver = JSONSaver(str(file_path))
        assert os.path.exists(os.path.dirname(file_path))

    def test_initialize_file_creates_empty_array(self, temp_file):
        """Тест инициализации файла с пустым массивом"""
        # Удаляем файл и создаем заново
        if os.path.exists(temp_file):
            os.unlink(temp_file)

        saver = JSONSaver(temp_file)
        assert os.path.exists(temp_file)

        with open(temp_file, "r", encoding="utf-8") as f:
            content = json.load(f)
        assert content == []

    def test_initialize_file_preserves_existing_content(self, temp_file):

        """Тест, что _initialize_file не перезаписывает существующий контент"""
        # Сначала записываем данные
        test_data = [{"name": "Test Vacancy"}]
        with open(temp_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        # Создаем saver - он не должен перезаписать данные
        saver = JSONSaver(temp_file)

        with open(temp_file, "r", encoding="utf-8") as f:
            content = json.load(f)
        assert content == test_data

    def test_add_vacancy(self, json_saver, mock_vacancy):
        """Тест добавления вакансии"""
        json_saver.add_vacancy(mock_vacancy)

        vacancies = json_saver.get_vacancy()
        assert len(vacancies) == 1
        assert vacancies[0]["name"] == "Python Developer"
        assert vacancies[0]["link"] == "https://hh.ru/vacancy/123"
        assert vacancies[0]["salary"] == 150000
        assert vacancies[0]["requirement"] == "Опыт работы с Python 3+"

    def test_add_multiple_vacancies(self, json_saver, mock_vacancy):
        """Тест добавления нескольких вакансий"""
        # Первая вакансия
        json_saver.add_vacancy(mock_vacancy)

        # Вторая вакансия
        vacancy2 = Mock()
        vacancy2.name = "Java Developer"
        vacancy2.link = "https://hh.ru/vacancy/456"
        vacancy2.salary = 120000
        vacancy2.requirement = "Опыт работы с Java"

        json_saver.add_vacancy(vacancy2)

        vacancies = json_saver.get_vacancy()
        assert len(vacancies) == 2
        assert vacancies[0]["name"] == "Python Developer"
        assert vacancies[1]["name"] == "Java Developer"

    def test_get_vacancy_empty_file(self, json_saver):
        """Тест получения вакансий из пустого файла"""
        vacancies = json_saver.get_vacancy()
        assert vacancies == []

    def test_get_vacancy_with_data(self, json_saver, mock_vacancy):
        """Тест получения вакансий с данными"""
        json_saver.add_vacancy(mock_vacancy)
        vacancies = json_saver.get_vacancy()
        assert len(vacancies) == 1
        assert isinstance(vacancies[0], dict)

    def test_delete_vacancy_success(self, json_saver, mock_vacancy):
        """Тест успешного удаления вакансии"""
        # Добавляем вакансию
        json_saver.add_vacancy(mock_vacancy)
        assert len(json_saver.get_vacancy()) == 1

        # Удаляем вакансию
        result = json_saver.delete_vacancy(mock_vacancy)

        # Проверяем результат
        assert result is True
        assert len(json_saver.get_vacancy()) == 0

    def test_delete_vacancy_not_found(self, json_saver, mock_vacancy):
        """Тест попытки удаления несуществующей вакансии"""
        result = json_saver.delete_vacancy(mock_vacancy)
        assert result is False

    def test_delete_specific_vacancy(self, json_saver, mock_vacancy):
        """Тест удаления конкретной вакансии из нескольких"""
        # Добавляем первую вакансию
        json_saver.add_vacancy(mock_vacancy)

        # Добавляем вторую вакансию
        vacancy2 = Mock()
        vacancy2.name = "Java Developer"
        vacancy2.link = "https://hh.ru/vacancy/456"
        vacancy2.salary = 120000
        vacancy2.requirement = "Опыт работы с Java"
        json_saver.add_vacancy(vacancy2)

        assert len(json_saver.get_vacancy()) == 2

        # Удаляем только первую вакансию
        result = json_saver.delete_vacancy(mock_vacancy)

        assert result is True
        vacancies = json_saver.get_vacancy()
        assert len(vacancies) == 1
        assert vacancies[0]["name"] == "Java Developer"

    def test_read_vacancies_file_not_found(self, json_saver):
        """Тест чтения при отсутствующем файле"""
        # Удаляем файл
        os.unlink(json_saver.file_path)

        vacancies = json_saver._read_vacancies()
        assert vacancies == []

    def test_read_vacancies_invalid_json(self, temp_file):
        """Тест чтения при поврежденном JSON"""
        # Записываем некорректный JSON
        with open(temp_file, "w", encoding="utf-8") as f:
            f.write("invalid json")

        saver = JSONSaver(temp_file)
        vacancies = saver._read_vacancies()
        assert vacancies == []

    def test_concrete_implementation(self):
        """Тест, что JSONSaver правильно реализует абстрактный класс"""
        saver = JSONSaver()
        assert isinstance(saver, AbstractSaver)
        assert hasattr(saver, "add_vacancy")
        assert hasattr(saver, "get_vacancy")
        assert hasattr(saver, "delete_vacancy")
        assert callable(saver.add_vacancy)
        assert callable(saver.get_vacancy)
        assert callable(saver.delete_vacancy)

    def test_close_method(self, json_saver):
        """Тест метода close"""
        # Метод должен существовать и не вызывать ошибок
        json_saver.close()

    @pytest.mark.parametrize(
        "vacancy_data",
        [
            # Различные типы зарплат
            {"name": "Test1", "link": "link1", "salary": 100000, "requirement": "req1"},
            {"name": "Test2", "link": "link2", "salary": 0, "requirement": "req2"},
            {"name": "Test3", "link": "link3", "salary": None, "requirement": "req3"},
            # Специальные символы
            {
                "name": "Test & Dev",
                "link": "link4",
                "salary": 50000,
                "requirement": "Python&Django",
            },
            # Пустые поля
            {"name": "", "link": "", "salary": 0, "requirement": ""},
        ],
    )
    def test_add_various_vacancy_types(self, json_saver, vacancy_data):
        """Тест добавления вакансий с различными данными"""
        vacancy = Mock()
        vacancy.name = vacancy_data["name"]
        vacancy.link = vacancy_data["link"]
        vacancy.salary = vacancy_data["salary"]
        vacancy.requirement = vacancy_data["requirement"]

        json_saver.add_vacancy(vacancy)

        vacancies = json_saver.get_vacancy()
        assert len(vacancies) == 1
        assert vacancies[0]["name"] == vacancy_data["name"]
        assert vacancies[0]["salary"] == vacancy_data["salary"]


class TestJSONSaverIntegration:
    """Интеграционные тесты для JSONSaver"""

    @pytest.fixture
    def integration_saver(self):
        """Фикстура для интеграционного тестирования"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            temp_path = f.name
        saver = JSONSaver(temp_path)
        yield saver
        if os.path.exists(temp_path):
            os.unlink(temp_path)

    def test_full_workflow(self, integration_saver):
        """Полный workflow: добавление -> получение -> удаление"""
        # Создаем mock вакансии
        vacancy1 = Mock()
        vacancy1.name = "Python Dev"
        vacancy1.link = "link1"
        vacancy1.salary = 100000
        vacancy1.requirement = "Python"

        vacancy2 = Mock()
        vacancy2.name = "Java Dev"
        vacancy2.link = "link2"
        vacancy2.salary = 90000
        vacancy2.requirement = "Java"

        # Добавляем вакансии
        integration_saver.add_vacancy(vacancy1)
        integration_saver.add_vacancy(vacancy2)

        # Проверяем получение
        vacancies = integration_saver.get_vacancy()
        assert len(vacancies) == 2

        # Удаляем одну вакансию
        result = integration_saver.delete_vacancy(vacancy1)
        assert result is True

        # Проверяем, что осталась одна вакансия
        vacancies = integration_saver.get_vacancy()
        assert len(vacancies) == 1
        assert vacancies[0]["name"] == "Java Dev"

        # Пытаемся удалить несуществующую вакансию
        result = integration_saver.delete_vacancy(vacancy1)
        assert result is False
