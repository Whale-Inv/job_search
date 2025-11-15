import json
import os
from abc import ABC, abstractmethod


class AbstractSaver(ABC):

    @abstractmethod
    def add_vacancy(self, vacancy):
        """
        Абстрактный метод для добавления вакансии
        """

        ...

    @abstractmethod
    def get_vacancy(self):
        """
        Абстрактный метод для получения вакансий
        """
        ...

    @abstractmethod
    def delete_vacancy(self, vacancy):
        """
        Абстрактный метод для удаления вакансии
        """
        ...


class JSONSaver(AbstractSaver):
    def __init__(self, file_path="../data/vacancies.json"):
        """
        инициализация конструктора
        """
        self.file_path = file_path
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        self._initialize_file()

    def _initialize_file(self):
        """Инициализирует файл с пустым массивом, если его нет"""
        if not os.path.exists(self.file_path) or os.path.getsize(self.file_path) == 0:
            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump([], file, ensure_ascii=False, indent=4)

    def add_vacancy(self, vacancy):
        """
        Метод добавления вакансии
        """
        vacancy_json = {
            "name": vacancy.name,
            "link": vacancy.link,
            "salary": vacancy.salary,
            "requirement": vacancy.requirement,
        }

        self._append_vacancy(vacancy_json)

    def _append_vacancy(self, vacancy_json):
        """Добавляет вакансию в конец файла"""
        # Читаем существующие данные
        vacancies = self._read_vacancies()

        # Добавляем новую вакансию
        vacancies.append(vacancy_json)

        # Перезаписываем файл с обновленным списком
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(vacancies, file, ensure_ascii=False, indent=4)

    def _read_vacancies(self):
        """Читает вакансии из файла"""
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def close(self):
        """Метод для закрытия ресурсов"""
        pass

    def get_vacancy(self):
        """
        Метод получения списка вакансий
        """
        return self._read_vacancies()

    def delete_vacancy(self, vacancy):
        """
        Удаляет вакансию из файла

        Args:
            vacancy: Объект Vacancy для удаления
        """
        vacancies = self._read_vacancies()

        # Создаем словарь для поиска
        vacancy_dict = {
            "name": vacancy.name,
            "link": vacancy.link,
            "salary": vacancy.salary,
            "requirement": vacancy.requirement,
        }

        # Ищем и удаляем вакансию
        initial_count = len(vacancies)
        vacancies = [v for v in vacancies if v != vacancy_dict]
        final_count = len(vacancies)

        if initial_count == final_count:
            print("Вакансия не найдена для удаления")
            return False

        # Записываем обновленный список обратно в файл
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(vacancies, file, ensure_ascii=False, indent=4)

        print(
            f"Вакансия успешно удалена. Удалено записей: {initial_count - final_count}"
        )
        return True
