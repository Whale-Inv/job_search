class Vacancy:
    """
    Класс предназначенный для работы с вакансиями.
    Реализованы магические методы для сравнения объектов по зарплате
    """

    __slots__ = (
        "__id",
        "__name",
        "__link",
        "__salary_from",
        "__salary_to",
        "__currency",
        "__requirement",
    )
    __id: int
    __name: str
    __link: str
    __salary_from: int
    __salary_to: int
    __currency: str
    __requirement: str

    def __init__(
        self, id_, name, link, salary_from, salary_to, currency, requirement
    ) -> None:
        """Инициализация конструктора"""
        self.__id = id_
        self.__name = name
        self.__link = link
        if isinstance(salary_from, int):
            self.__salary_from = salary_from
        else:
            self.__salary_from = 0
        if isinstance(salary_to, int):
            self.__salary_to = salary_to
        else:
            self.__salary_to = 0
        if isinstance(currency, str):
            self.__currency = currency
        else:
            self.__currency = "руб."
        self.__requirement = requirement

    @property
    def id_(self) -> int:
        """
        Возвращает ID вакансии
        """
        return self.__id

    @property
    def name(self) -> str:
        """
        Возвращает название вакансии
        """
        return self.__name

    @property
    def link(self) -> str:
        """
        Возвращает ссылку на вакансию
        """
        return self.__link

    @property
    def salary(self) -> int | str:
        """Возвращает зарплату указанную в вакансии"""
        return int(max(self.__salary_from, self.__salary_to))

    @property
    def currency(self) -> str:
        """Возвращает валюту зарплаты"""
        return self.__currency

    @property
    def requirement(self) -> str:
        """Возвращает требования вакансии"""
        return self.__requirement

    def __lt__(self, other) -> bool:
        """Метод сравнения уровня зарплат по критерию 'меньше (<) '"""
        return self.salary < other.salary

    def __gt__(self, other) -> bool:
        """Метод сравнения по критерию 'больше (>)'"""
        return self.salary > other.salary

    def __eq__(self, other) -> bool:
        """Метод проверки равенства зарплат (==)"""
        return self.salary == other.salary

    def __str__(self) -> str:
        """Метод возвращает строку с атрибутами класса в заданном виде"""
        salary_value = self.salary
        if not self.salary:
            salary_value = "Зарплата не указана"

        return f"ID: {self.id_}, название вакансии: {self.name}, ссылка: {self.link}, зарплата: {salary_value} {self.currency},\
        требования: {self.requirement}"

    @classmethod
    def cast_to_object_list(cls, vacancies: list) -> list:
        """
        Метод возвращает список объектов класса
        """

        vacancies_obj: list = []
        for vacancy in vacancies:
            id_ = int(vacancy["id"])
            name = vacancy["name"]
            link = vacancy["alternate_url"]
            salary_from = Vacancy.validate(vacancy, "from")
            salary_to = Vacancy.validate(vacancy, "to")
            currency = Vacancy.validate(vacancy, "currency")
            requirement = vacancy["snippet"]["requirement"]

            vacancies_obj.append(
                cls(id_, name, link, salary_from, salary_to, currency, requirement)
            )

        return vacancies_obj

    @classmethod
    def __validate_salary(cls, vacancy: dict, check_date: str) -> int | str:
        """Класс-метод проверяет валидность salary fields"""
        try:
            salary = int(vacancy["salary"][check_date])
        except Exception:
            salary = 0
        return salary

    @classmethod
    def validate(cls, vacancy: dict, check_date: str):
        """Класс-метод возвращает валидные данные зарплаты"""
        return cls.__validate_salary(vacancy, check_date)
