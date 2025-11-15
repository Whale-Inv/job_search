from unittest.mock import Mock, patch

import pytest
import requests

from src.api_connect import HeadHunterAPI, Parser


class TestParserABC:
    """Тесты для абстрактного класса Parser"""

    def test_parser_is_abstract(self):
        """Проверка, что Parser является абстрактным классом"""
        with pytest.raises(TypeError):
            Parser()

    def test_abstract_methods_exist(self):
        """Проверка наличия абстрактных методов"""
        assert hasattr(Parser, "_load_vacancies")
        assert hasattr(Parser, "get_vacancies")
        assert Parser._load_vacancies.__isabstractmethod__
        assert Parser.get_vacancies.__isabstractmethod__


class TestHeadHunterAPI:
    """Тесты для класса HeadHunterAPI"""

    @pytest.fixture
    def hh_api(self):
        """Фикстура для создания экземпляра HeadHunterAPI"""
        return HeadHunterAPI()

    @pytest.fixture
    def mock_vacancy_data(self):
        """Фикстура с mock-данными вакансии"""
        return {
            "items": [
                {
                    "id": "1",
                    "name": "Python Developer",
                    "alternate_url": "http://example.com/vacancy/1",
                    "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                    "snippet": {"requirement": "Python experience"},
                },
                {
                    "id": "2",
                    "name": "Java Developer",
                    "alternate_url": "http://example.com/vacancy/2",
                    "salary": None,
                    "snippet": {"requirement": "Java experience"},
                },
            ]
        }

    def test_initialization(self, hh_api):
        """Тест инициализации класса"""
        assert hh_api.url == "https://api.hh.ru/vacancies"
        assert hh_api.headers == {"User-Agent": "HH-User-Agent"}
        assert hh_api.params == {"text": "", "page": 0, "per_page": 2}
        assert hh_api.vacancies == []

    @patch("src.api_connect.requests.get")
    def test_load_vacancies_success(self, mock_get, hh_api, mock_vacancy_data):
        """Тест успешной загрузки вакансий"""
        # Настраиваем mock
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_vacancy_data
        mock_get.return_value = mock_response

        # Вызываем метод
        result = hh_api._load_vacancies("python")

        # Проверяем результаты
        assert len(result) == 40  # 2 вакансии × 20 страниц
        assert hh_api.params["text"] == "python"
        assert mock_get.call_count == 20

        # Проверяем, что параметры передавались правильно
        mock_get.assert_called_with(
            hh_api.url, headers=hh_api.headers, params=hh_api.params
        )

    @patch("src.api_connect.requests.get")
    def test_load_vacancies_error(self, mock_get, hh_api):
        """Тест обработки ошибки при загрузке вакансий"""
        # Настраиваем mock для ошибки
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        # Вызываем метод и проверяем вывод
        result = hh_api._load_vacancies("python")

        # Проверяем, что при ошибке возвращается пустой список
        assert result == []
        assert mock_get.call_count == 20

    @patch("src.api_connect.requests.get")
    def test_get_vacancies_method(self, mock_get, hh_api, mock_vacancy_data):
        """Тест публичного метода get_vacancies"""
        # Настраиваем mock
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_vacancy_data
        mock_get.return_value = mock_response

        # Вызываем публичный метод
        result = hh_api.get_vacancies("python")

        # Проверяем, что он вызывает _load_vacancies и возвращает результат
        assert len(result) == 40
        assert hh_api.params["text"] == "python"

    @patch("src.api_connect.requests.get")
    def test_pagination_logic(self, mock_get, hh_api, mock_vacancy_data):
        """Тест логики пагинации"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_vacancy_data
        mock_get.return_value = mock_response

        hh_api._load_vacancies("python")

        # Проверяем, что прошли по всем страницам (0-19)
        assert mock_get.call_count == 20
        assert hh_api.params["page"] == 20

    @pytest.mark.parametrize(
        "keyword",
        ["python", "java developer", "data scientist", "", "very long keyword" * 10],
    )
    @patch("src.api_connect.requests.get")
    def test_different_keywords(self, mock_get, hh_api, keyword, mock_vacancy_data):
        """Тест с различными ключевыми словами"""

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_vacancy_data
        mock_get.return_value = mock_response

        result = hh_api.get_vacancies(keyword)

        assert hh_api.params["text"] == keyword
        assert len(result) == 40

    @patch("src.api_connect.requests.get")
    def test_concrete_implementation(self, mock_get):
        """Тест, что HeadHunterAPI правильно реализует абстрактный класс"""
        # Проверяем, что можно создать экземпляр (не абстрактный)
        api = HeadHunterAPI()
        assert isinstance(api, Parser)

        # Проверяем, что методы реализованы
        assert hasattr(api, "_load_vacancies")
        assert hasattr(api, "get_vacancies")
        assert callable(api._load_vacancies)
        assert callable(api.get_vacancies)
