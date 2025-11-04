import pytest

from src.vacancy import Vacancy


class TestVacancyInitialization:
    """Тесты инициализации класса Vacancy"""


    def test_initialization_valid_data(self):
        """Тест инициализации с валидными данными"""
        vacancy = Vacancy(
            id_=1,
            name="Python Developer",
            link="https://hh.ru/vacancy/1",
            salary_from=100000,
            salary_to=150000,
            currency="RUR",
            requirement="Опыт работы с Python",
        )

        assert vacancy.id_ == 1
        assert vacancy.name == "Python Developer"
        assert vacancy.link == "https://hh.ru/vacancy/1"
        assert vacancy.currency == "RUR"
        assert vacancy.requirement == "Опыт работы с Python"
        assert vacancy.salary == 150000  # Проверяем через свойство salary

    def test_initialization_invalid_salary_from(self):
        """Тест инициализации с невалидным salary_from"""
        vacancy = Vacancy(
            id_=1,
            name="Python Developer",
            link="https://hh.ru/vacancy/1",
            salary_from="invalid",
            salary_to=150000,
            currency="RUR",
            requirement="Опыт работы с Python",
        )

        # Проверяем через свойство salary, а не приватные атрибуты
        assert vacancy.salary == 150000

    def test_initialization_invalid_salary_to(self):
        """Тест инициализации с невалидным salary_to"""
        vacancy = Vacancy(
            id_=1,
            name="Python Developer",
            link="https://hh.ru/vacancy/1",
            salary_from=100000,
            salary_to=None,
            currency="RUR",
            requirement="Опыт работы с Python",
        )

        assert vacancy.salary == 100000

    def test_initialization_invalid_currency(self):
        """Тест инициализации с невалидной валютой"""
        vacancy = Vacancy(
            id_=1,
            name="Python Developer",
            link="https://hh.ru/vacancy/1",
            salary_from=100000,
            salary_to=150000,
            currency=123,
            requirement="Опыт работы с Python",
        )

        assert vacancy.currency == "руб."

    @pytest.mark.parametrize(
        "salary_from,salary_to,expected_salary",
        [
            (100000, 150000, 150000),  # salary_to больше
            (150000, 100000, 150000),  # salary_from больше
            (100000, 100000, 100000),  # равные значения
            (0, 100000, 100000),  # salary_from = 0
            (100000, 0, 100000),  # salary_to = 0
            (0, 0, 0),  # оба нуля
        ],
    )
    def test_salary_property(self, salary_from, salary_to, expected_salary):
        """Тест свойства salary с различными комбинациями зарплат"""
        vacancy = Vacancy(
            id_=1,
            name="Test",
            link="https://test.com",
            salary_from=salary_from,
            salary_to=salary_to,
            currency="RUR",
            requirement="Test",
        )

        assert vacancy.salary == expected_salary

    def test_slots_restriction(self):
        """Тест ограничения атрибутов через __slots__"""
        vacancy = Vacancy(1, "Test", "link", 100000, 150000, "RUR", "req")

        with pytest.raises(AttributeError):
            vacancy.non_existent_attr = "test"


class TestVacancyComparisonMethods:
    """Тесты магических методов сравнения"""

    @pytest.fixture
    def low_salary_vacancy(self):
        """Фикстура для вакансии с низкой зарплатой"""
        return Vacancy(1, "Low", "link1", 50000, 60000, "RUR", "req1")

    @pytest.fixture
    def medium_salary_vacancy(self):
        """Фикстура для вакансии со средней зарплатой"""
        return Vacancy(2, "Medium", "link2", 100000, 120000, "RUR", "req2")

    @pytest.fixture
    def high_salary_vacancy(self):
        """Фикстура для вакансии с высокой зарплатой"""
        return Vacancy(3, "High", "link3", 200000, 250000, "RUR", "req3")

    def test_less_than(self, low_salary_vacancy, medium_salary_vacancy):
        """Тест оператора < (меньше)"""
        assert low_salary_vacancy < medium_salary_vacancy
        assert not medium_salary_vacancy < low_salary_vacancy

    def test_greater_than(self, medium_salary_vacancy, high_salary_vacancy):
        """Тест оператора > (больше)"""
        assert high_salary_vacancy > medium_salary_vacancy
        assert not medium_salary_vacancy > high_salary_vacancy

    def test_equal(self):
        """Тест оператора == (равно)"""
        vacancy1 = Vacancy(1, "V1", "link1", 100000, 120000, "RUR", "req1")
        vacancy2 = Vacancy(
            2, "V2", "link2", 120000, 120000, "RUR", "req2"
        )  # Обе имеют salary = 120000

        assert vacancy1 == vacancy2

    def test_not_equal(self, low_salary_vacancy, high_salary_vacancy):
        """Тест неравенства"""
        assert low_salary_vacancy != high_salary_vacancy

    def test_comparison_chain(
        self, low_salary_vacancy, medium_salary_vacancy, high_salary_vacancy
    ):
        """Тест цепочки сравнений"""
        assert low_salary_vacancy < medium_salary_vacancy < high_salary_vacancy
        assert high_salary_vacancy > medium_salary_vacancy > low_salary_vacancy


class TestVacancyStringRepresentation:
    """Тесты строкового представления"""

    def test_str_representation_with_salary(self):
        """Тест __str__ с указанной зарплатой"""
        vacancy = Vacancy(
            id_=1,
            name="Python Developer",
            link="https://hh.ru/vacancy/1",
            salary_from=100000,
            salary_to=150000,
            currency="RUR",
            requirement="Опыт работы с Python",
        )

        result = str(vacancy)
        assert "ID: 1" in result
        assert "название вакансии: Python Developer" in result
        assert "ссылка: https://hh.ru/vacancy/1" in result
        assert "зарплата: 150000 RUR" in result
        assert "требования: Опыт работы с Python" in result

    def test_str_representation_zero_salary(self):
        """Тест __str__ с нулевой зарплатой"""
        vacancy = Vacancy(
            id_=1,
            name="Python Developer",
            link="https://hh.ru/vacancy/1",
            salary_from=0,
            salary_to=0,
            currency="RUR",
            requirement="Опыт работы с Python",
        )

        result = str(vacancy)

        assert "зарплата: Зарплата не указана RUR" in result


class TestVacancyClassMethods:
    """Тесты классовых методов"""

    @pytest.fixture
    def sample_vacancy_data(self):
        """Фикстура с примером данных вакансии из API"""
        return [
            {
                "id": "1",
                "name": "Python Developer",
                "alternate_url": "https://hh.ru/vacancy/1",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "snippet": {"requirement": "Опыт работы с Python"},
            },
            {
                "id": "2",
                "name": "Java Developer",
                "alternate_url": "https://hh.ru/vacancy/2",
                "salary": {"from": 90000, "to": 120000, "currency": "RUR"},
                "snippet": {"requirement": "Опыт работы с Java"},
            },
            {
                "id": "3",
                "name": "No Salary Developer",
                "alternate_url": "https://hh.ru/vacancy/3",
                "salary": None,
                "snippet": {"requirement": "Опыт не требуется"},
            },
        ]

    def test_cast_to_object_list_valid_data(self, sample_vacancy_data):
        """Тест преобразования списка словарей в объекты Vacancy"""
        vacancies = Vacancy.cast_to_object_list(sample_vacancy_data)

        assert len(vacancies) == 3
        assert all(isinstance(vac, Vacancy) for vac in vacancies)

        # Проверяем первую вакансию через публичные свойства
        python_vacancy = vacancies[0]
        assert python_vacancy.id_ == 1
        assert python_vacancy.name == "Python Developer"
        assert python_vacancy.link == "https://hh.ru/vacancy/1"
        assert python_vacancy.salary == 150000  # max(100000, 150000)
        assert python_vacancy.currency == "руб."
        assert python_vacancy.requirement == "Опыт работы с Python"

        # Проверяем вакансию без зарплаты
        no_salary_vacancy = vacancies[2]
        assert no_salary_vacancy.salary == 0

    def test_cast_to_object_list_empty_list(self):
        """Тест преобразования пустого списка"""
        vacancies = Vacancy.cast_to_object_list([])
        assert vacancies == []

    def test_validate_salary_valid_data(self):
        """Тест валидации валидных данных зарплаты"""
        vacancy_data = {"salary": {"from": 100000, "to": 150000, "currency": "RUR"}}

        salary_from = Vacancy.validate(vacancy_data, "from")
        salary_to = Vacancy.validate(vacancy_data, "to")

        assert salary_from == 100000
        assert salary_to == 150000

    def test_validate_salary_missing_fields(self):
        """Тест валидации с отсутствующими полями"""
        vacancy_data = {
            "salary": {
                "from": 100000
                # отсутствует 'to'
            }
        }

        salary_to = Vacancy.validate(vacancy_data, "to")
        assert salary_to == 0

    def test_validate_salary_none_salary(self):
        """Тест валидации с salary = None"""
        vacancy_data = {"salary": None}

        salary_from = Vacancy.validate(vacancy_data, "from")
        assert salary_from == 0

    def test_validate_salary_missing_salary_key(self):
        """Тест валидации при отсутствии ключа salary"""
        vacancy_data = {}

        salary_from = Vacancy.validate(vacancy_data, "from")
        assert salary_from == 0

    @pytest.mark.parametrize(
        "vacancy_data,field,expected",
        [
            ({"salary": {"from": "100000"}}, "from", 100000),  # строка вместо числа
            ({"salary": {"from": None}}, "from", 0),  # None значение
            ({"salary": {"from": 100000.5}}, "from", 100000),  # float значение
        ],
    )
    def test_validate_salary_edge_cases(self, vacancy_data, field, expected):
        """Тест валидации зарплаты с различными граничными случаями"""
        result = Vacancy.validate(vacancy_data, field)
        assert result == expected


class TestVacancyProperties:
    """Тесты свойств класса Vacancy"""

    def test_readonly_properties(self):
        """Тест, что свойства только для чтения"""
        vacancy = Vacancy(1, "Test", "link", 100000, 150000, "RUR", "req")

        # Проверяем, что нельзя изменить свойства
        with pytest.raises(AttributeError):
            vacancy.id_ = 2
        with pytest.raises(AttributeError):
            vacancy.name = "New Name"
        with pytest.raises(AttributeError):
            vacancy.salary = 200000

    def test_property_types(self):
        """Тест типов возвращаемых значений свойств"""
        vacancy = Vacancy(1, "Test", "link", 100000, 150000, "RUR", "req")

        assert isinstance(vacancy.id_, int)
        assert isinstance(vacancy.name, str)
        assert isinstance(vacancy.link, str)
        assert isinstance(vacancy.salary, int)
        assert isinstance(vacancy.currency, str)
        assert isinstance(vacancy.requirement, str)


class TestVacancyIntegration:
    """Интеграционные тесты класса Vacancy"""

    @pytest.fixture
    def sample_vacancy_data(self):
        """Фикстура с примером данных вакансии из API"""
        return [
            {
                "id": "1",
                "name": "Python Developer",
                "alternate_url": "https://hh.ru/vacancy/1",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "snippet": {"requirement": "Опыт работы с Python"},
            },
            {
                "id": "2",
                "name": "Java Developer",
                "alternate_url": "https://hh.ru/vacancy/2",
                "salary": {"from": 90000, "to": 120000, "currency": "RUR"},
                "snippet": {"requirement": "Опыт работы с Java"},
            },
            {
                "id": "3",
                "name": "No Salary Developer",
                "alternate_url": "https://hh.ru/vacancy/3",
                "salary": None,
                "snippet": {"requirement": "Опыт не требуется"},
            },
        ]

    def test_full_workflow(self, sample_vacancy_data):
        """Полный workflow: создание -> сравнение -> строковое представление"""
        # Создаем объекты из данных API
        vacancies = Vacancy.cast_to_object_list(sample_vacancy_data)

        # Проверяем создание
        assert len(vacancies) == 3

        # Сортируем по зарплате (должны работать магические методы)
        sorted_vacancies = sorted(vacancies, reverse=True)

        # Проверяем порядок сортировки
        assert sorted_vacancies[0].name == "Python Developer"  # 150000
        assert sorted_vacancies[1].name == "Java Developer"  # 120000
        assert sorted_vacancies[2].name == "No Salary Developer"  # 0

        # Проверяем строковое представление
        for vacancy in sorted_vacancies:
            str_repr = str(vacancy)
            assert vacancy.name in str_repr
            assert vacancy.link in str_repr
            assert "зарплата:" in str_repr

    def test_comparison_with_different_objects(self):
        """Тест сравнения с объектами других типов"""
        vacancy = Vacancy(1, "Test", "link", 100000, 150000, "RUR", "req")

        # Сравнение с не-Vacancy объектом должно вызывать ошибку
        with pytest.raises(AttributeError):
            result = vacancy < "not a vacancy"

        with pytest.raises(AttributeError):
            result = vacancy > 123
