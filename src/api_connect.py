from abc import ABC, abstractmethod

import requests


class Parser(ABC):

    """Абстрактный метод для работы с API hh.ru"""

    @abstractmethod
    def _load_vacancies(self, keyword) -> list:
        """Абстрактный метод получения вакансий с hh.ru"""
        ...

    @abstractmethod
    def get_vacancies(self, query) -> list:
        ...


class HeadHunterAPI(Parser):
    """Класс для работы с API HeadHunter"""

    __slots__ = ("url", "headers", "params", "vacancies")

    def __init__(self) -> None:
        """Инициализация конструктора"""

        self.url: str = "https://api.hh.ru/vacancies"
        self.headers: dict = {"User-Agent": "HH-User-Agent"}
        self.params: dict = {"text": "", "page": 0, "per_page": 2}
        self.vacancies: list = []

    def _load_vacancies(self, keyword) -> list:
        """Метод получения вакансий с hh.ru"""
        self.params["text"] = keyword
        while self.params.get("page") != 20:
            response = requests.get(self.url, headers=self.headers, params=self.params)
            if response.status_code == 200:
                vacancies = response.json()["items"]
                self.vacancies.extend(vacancies)
            else:
                print(f"Что-то пошло не так, код ошибки: , {response.status_code}")
            self.params["page"] += 1
        return self.vacancies

    def get_vacancies(self, keyword) -> list:
        """
        Метод получает вакансии с hh.ru
        """
        return self._load_vacancies(keyword)
