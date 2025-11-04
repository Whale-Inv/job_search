import sys
from io import StringIO
from unittest.mock import Mock, patch

import pytest

from src.utils import (
    filter_vacancies,
    get_top_vacancies,
    get_vacancies_by_salary,
    print_vacancies,
    sort_vacancies,
)


class TestFilterVacancies:
    """Тесты для функции filter_vacancies"""

    @pytest.fixture
    def mock_vacancies(self):
        """Фикстура для создания mock-вакансий"""
        vacancy1 = Mock()
        vacancy1.name = "Python Developer"
        vacancy1.requirement = "Опыт работы с Python и Django"

        vacancy2 = Mock()
        vacancy2.name = "Java Developer"
        vacancy2.requirement = "Опыт работы с Java Spring"

        vacancy3 = Mock()
        vacancy3.name = "Data Scientist"
        vacancy3.requirement = "Python, ML, Data Analysis"

        return [vacancy1, vacancy2, vacancy3]

    def test_filter_vacancies_empty_filter_words(self, mock_vacancies):
        """Тест с пустым списком ключевых слов"""
        result = filter_vacancies(mock_vacancies, [])
        assert result == mock_vacancies

    def test_filter_vacancies_none_filter_words(self, mock_vacancies):
        """Тест с None в качестве filter_words"""
        result = filter_vacancies(mock_vacancies, None)
        assert result == mock_vacancies

    def test_filter_vacancies_single_word(self, mock_vacancies):
        """Тест с одним ключевым словом"""
        result = filter_vacancies(mock_vacancies, ["python"])
        assert len(result) == 2
        assert all(
            "python" in vac.name.lower() or "python" in vac.requirement.lower()
            for vac in result
        )

    def test_filter_vacancies_multiple_words(self, mock_vacancies):
        """Тест с несколькими ключевыми словами"""
        result = filter_vacancies(mock_vacancies, ["java", "data"])
        assert len(result) == 2
        names = [vac.name for vac in result]
        assert "Java Developer" in names
        assert "Data Scientist" in names

    def test_filter_vacancies_case_insensitive(self, mock_vacancies):
        """Тест регистронезависимости"""
        result = filter_vacancies(mock_vacancies, ["PYTHON"])
        assert len(result) == 2

    def test_filter_vacancies_no_matches(self, mock_vacancies):
        """Тест, когда нет совпадений"""
        result = filter_vacancies(mock_vacancies, ["javascript"])
        assert result == []

    def test_filter_vacancies_partial_matches(self, mock_vacancies):
        """Тест частичных совпадений"""
        result = filter_vacancies(mock_vacancies, ["dev"])
        assert len(result) == 2

    def test_filter_vacancies_empty_vacancies_list(self):
        """Тест с пустым списком вакансий"""
        result = filter_vacancies([], ["python"])
        assert result == []

    @pytest.mark.parametrize(
        "filter_words,expected_count",
        [
            (["python"], 2),
            (["java"], 1),
            (["spring"], 1),
            (["django"], 1),
            (["python", "java"], 3),
            (["ruby"], 0),
        ],
    )
    def test_filter_vacancies_parametrized(
        self, mock_vacancies, filter_words, expected_count
    ):
        """Параметризованный тест различных фильтров"""
        result = filter_vacancies(mock_vacancies, filter_words)
        assert len(result) == expected_count


class TestGetVacanciesBySalary:
    """Тесты для функции get_vacancies_by_salary"""

    @pytest.fixture
    def mock_vacancies_with_salary(self):
        """Фикстура для создания mock-вакансий с зарплатами"""
        vacancy1 = Mock()
        vacancy1.salary = 100000

        vacancy2 = Mock()
        vacancy2.salary = 150000

        vacancy3 = Mock()
        vacancy3.salary = 200000

        vacancy4 = Mock()
        vacancy4.salary = 80000

        return [vacancy1, vacancy2, vacancy3, vacancy4]

    def test_get_vacancies_by_salary_valid_range(self, mock_vacancies_with_salary):
        """Тест с валидным диапазоном зарплат"""
        result = get_vacancies_by_salary(mock_vacancies_with_salary, "90000-180000")
        assert len(result) == 2
        salaries = [vac.salary for vac in result]
        assert 100000 in salaries
        assert 150000 in salaries
        assert 200000 not in salaries
        assert 80000 not in salaries

    def test_get_vacancies_by_salary_edge_cases(self, mock_vacancies_with_salary):
        """Тест граничных значений"""
        result = get_vacancies_by_salary(mock_vacancies_with_salary, "100000-200000")
        assert len(result) == 3

    def test_get_vacancies_by_salary_no_matches(self, mock_vacancies_with_salary):
        """Тест, когда нет вакансий в диапазоне"""
        result = get_vacancies_by_salary(mock_vacancies_with_salary, "300000-400000")
        assert result == []

    def test_get_vacancies_by_salary_all_matches(self, mock_vacancies_with_salary):
        """Тест, когда все вакансии в диапазоне"""
        result = get_vacancies_by_salary(mock_vacancies_with_salary, "50000-250000")
        assert len(result) == 4

    def test_get_vacancies_by_salary_empty_list(self):
        """Тест с пустым списком вакансий"""
        result = get_vacancies_by_salary([], "50000-100000")
        assert result == []

    def test_get_vacancies_by_salary_none_list(self):
        """Тест с None вместо списка"""
        result = get_vacancies_by_salary(None, "50000-100000")
        assert result == []

    @pytest.mark.parametrize(
        "salary_range,expected_count",
        [
            ("80000-250000", 4),
            ("100000-150000", 2),
            ("150000-200000", 2),
            ("180000-190000", 0),
            ("0-50000", 0),
        ],
    )
    def test_get_vacancies_by_salary_parametrized(
        self, mock_vacancies_with_salary, salary_range, expected_count
    ):
        """Параметризованный тест различных диапазонов зарплат"""
        result = get_vacancies_by_salary(mock_vacancies_with_salary, salary_range)
        assert len(result) == expected_count


class TestSortVacancies:
    """Тесты для функции sort_vacancies"""

    @pytest.fixture
    def mock_vacancies_unsorted(self):
        """Фикстура для создания неотсортированных mock-вакансий"""
        vacancy1 = Mock()
        vacancy1.salary = 80000

        vacancy2 = Mock()
        vacancy2.salary = 120000

        vacancy3 = Mock()
        vacancy3.salary = 100000

        return [vacancy1, vacancy2, vacancy3]

    def test_sort_vacancies_descending_order(self, mock_vacancies_unsorted):
        """Тест сортировки по убыванию зарплаты"""
        result = sort_vacancies(mock_vacancies_unsorted)
        assert len(result) == 3
        assert result[0].salary == 120000
        assert result[1].salary == 100000
        assert result[2].salary == 80000

    def test_sort_vacancies_empty_list(self):
        """Тест с пустым списком"""
        result = sort_vacancies([])
        assert result == []

    def test_sort_vacancies_none_list(self):
        """Тест с None вместо списка"""
        result = sort_vacancies(None)
        assert result == []

    def test_sort_vacancies_single_element(self):
        """Тест с одним элементом"""
        vacancy = Mock()
        vacancy.salary = 100000
        result = sort_vacancies([vacancy])
        assert result == [vacancy]

    def test_sort_vacancies_same_salaries(self):
        """Тест с одинаковыми зарплатами"""
        vacancy1 = Mock()
        vacancy1.salary = 100000
        vacancy2 = Mock()
        vacancy2.salary = 100000
        vacancy3 = Mock()
        vacancy3.salary = 100000

        result = sort_vacancies([vacancy1, vacancy2, vacancy3])
        assert len(result) == 3


class TestGetTopVacancies:
    """Тесты для функции get_top_vacancies"""

    @pytest.fixture
    def mock_sorted_vacancies(self):
        """Фикстура для создания отсортированных mock-вакансий"""
        vacancies = []
        for i in range(5):
            vacancy = Mock()
            vacancy.salary = (5 - i) * 20000  # 100000, 80000, 60000, 40000, 20000
            vacancies.append(vacancy)
        return vacancies

    def test_get_top_vacancies_valid_number(self, mock_sorted_vacancies):
        """Тест с валидным числом N"""
        result = get_top_vacancies(mock_sorted_vacancies, 3)
        assert len(result) == 3

    def test_get_top_vacancies_zero_number(self, mock_sorted_vacancies):
        """Тест с N=0"""
        result = get_top_vacancies(mock_sorted_vacancies, 0)
        assert result == []

    def test_get_top_vacancies_negative_number(self, mock_sorted_vacancies):
        """Тест с отрицательным N"""
        result = get_top_vacancies(mock_sorted_vacancies, -1)
        assert result == []

    def test_get_top_vacancies_all_vacancies(self, mock_sorted_vacancies):
        """Тест, когда запрашиваются все вакансии"""
        result = get_top_vacancies(mock_sorted_vacancies, 5)
        assert len(result) == 5

    def test_get_top_vacancies_string_input(self, mock_sorted_vacancies):
        """Тест со строковым вводом"""
        result = get_top_vacancies(mock_sorted_vacancies, "3")
        assert len(result) == 3

    @patch("builtins.input", return_value="2")
    def test_get_top_vacancies_with_correction(
        self, mock_input, mock_sorted_vacancies, capfd
    ):
        """Тест с коррекцией числа (слишком большое число)"""
        result = get_top_vacancies(mock_sorted_vacancies, 10)

        # Проверяем вывод предупреждения
        out, _ = capfd.readouterr()
        assert "Введенное число 10 больше количества вакансий 5" in out

        # Проверяем, что запрашивался новый ввод
        mock_input.assert_called_once()

        # Проверяем результат (2 вакансии)
        assert len(result) == 2

    @patch("builtins.input", return_value="-1")
    def test_get_top_vacancies_correction_to_negative(
        self, mock_input, mock_sorted_vacancies, capfd
    ):
        """Тест, когда коррекция приводит к отрицательному числу"""
        result = get_top_vacancies(mock_sorted_vacancies, 10)
        assert result == []

    @patch("builtins.input", return_value="invalid")
    def test_get_top_vacancies_invalid_correction(
        self, mock_input, mock_sorted_vacancies, capfd
    ):

        """Тест с невалидным исправлением"""
        result = get_top_vacancies(mock_sorted_vacancies, 10)

        out, _ = capfd.readouterr()
        assert "Ошибка: введите корректное число" in out
        assert result == mock_sorted_vacancies

    def test_get_top_vacancies_invalid_initial_input(
        self, mock_sorted_vacancies, capfd
    ):
        """Тест с невалидным начальным вводом"""
        result = get_top_vacancies(mock_sorted_vacancies, "invalid")

        out, _ = capfd.readouterr()
        assert "Ошибка: введите корректное число" in out
        assert result == mock_sorted_vacancies


class TestPrintVacancies:
    """Тесты для функции print_vacancies"""

    @pytest.fixture
    def mock_vacancies_for_print(self):
        """Фикстура для создания mock-вакансий для печати"""
        vacancy1 = Mock()
        vacancy1.__str__ = Mock(
            return_value="Вакансия 1: Python Developer - 100000 руб."
        )

        vacancy2 = Mock()
        vacancy2.__str__ = Mock(return_value="Вакансия 2: Java Developer - 120000 руб.")

        return [vacancy1, vacancy2]

    def test_print_vacancies(self, mock_vacancies_for_print, capfd):
        """Тест вывода вакансий"""
        print_vacancies(mock_vacancies_for_print)

        out, _ = capfd.readouterr()
        assert "Вакансия 1: Python Developer - 100000 руб." in out
        assert "Вакансия 2: Java Developer - 120000 руб." in out

    def test_print_vacancies_empty_list(self, capfd):
        """Тест вывода пустого списка"""
        print_vacancies([])

        out, _ = capfd.readouterr()
        assert out == ""  # Ничего не должно выводиться


class TestIntegration:
    """Интеграционные тесты полного workflow"""

    @pytest.fixture
    def sample_vacancies(self):
        """Фикстура для создания тестовых вакансий"""
        vacancies = []

        data = [
            ("Python Developer", "Python Django Flask", 120000),
            ("Java Developer", "Java Spring Hibernate", 100000),
            ("Data Scientist", "Python ML AI", 150000),
            ("Frontend Developer", "JavaScript React", 90000),
            ("Backend Developer", "Python Java SQL", 110000),
        ]

        for name, requirement, salary in data:
            vacancy = Mock()
            vacancy.name = name
            vacancy.requirement = requirement
            vacancy.salary = salary
            vacancy.__str__ = Mock(return_value=f"{name} - {salary} руб.")
            vacancies.append(vacancy)

        return vacancies

    def test_full_workflow(self, sample_vacancies, capfd):
        """Полный workflow: фильтрация -> зарплата -> сортировка -> топ N -> вывод"""
        # 1. Фильтрация по ключевым словам
        filtered = filter_vacancies(sample_vacancies, ["python"])
        assert len(filtered) == 3

        # 2. Фильтрация по зарплате
        by_salary = get_vacancies_by_salary(filtered, "100000-140000")
        assert len(by_salary) == 2

        # 3. Сортировка
        sorted_vacancies = sort_vacancies(by_salary)
        assert sorted_vacancies[0].salary == 120000
        assert sorted_vacancies[1].salary == 110000

        # 4. Получение топ N
        top_vacancies = get_top_vacancies(sorted_vacancies, 1)
        assert len(top_vacancies) == 1

        # 5. Вывод
        print_vacancies(top_vacancies)
        out, _ = capfd.readouterr()
        assert "Python Developer - 120000 руб." in out
