def filter_vacancies(vacancies_list, filter_words):
    """Функция, которая выбирает вакансии по заданным ключевым словам"""

    if not filter_words:
        return vacancies_list

    filter_vacancies_obj = []
    for vacancy in vacancies_list:
        for word in filter_words:
            if (
                word.lower() in vacancy.name.lower()
                or word.lower() in getattr(vacancy, "requirement", "").lower()
            ):
                filter_vacancies_obj.append(vacancy)
    return filter_vacancies_obj


def get_vacancies_by_salary(filtered_vacancies, salary_range):
    """
    функция принимает отфильтрованный список вакансий по заданным словам и возвращает
    список вакансий в заданной вилке зарплат
    """
    if not filtered_vacancies:
        return []
    salary_filter = [int(x.strip()) for x in salary_range.split("-")]

    filtered_by_salary = [
        vacancy
        for vacancy in filtered_vacancies
        if salary_filter[0] <= vacancy.salary <= salary_filter[1]
    ]

    return filtered_by_salary


def sort_vacancies(ranged_vacancies: list):
    """Функция сортирует вакансии по уровню зарплаты"""
    if not ranged_vacancies:
        return []
    return sorted(ranged_vacancies, key=lambda x: x.salary, reverse=True)


def get_top_vacancies(sorted_vacancies: list, top_n: int | str):
    """
    Функция принимает на вход отсортированный список вакансий и выводит топN (n - число введенное пользователем)
    вакансий
    """
    try:
        top_n = int(top_n)

        if top_n <= 0:
            print("Число должно быть положительным")
            return []

        while top_n > len(sorted_vacancies):
            print(
                f"Введенное число {top_n} больше количества вакансий {len(sorted_vacancies)}"
            )
            try:
                top_n = int(input("введите меньшее число: "))
                if top_n <= 0:
                    return []
            except (ValueError, TypeError):
                print("Ошибка: введите корректное число")
                return sorted_vacancies

        return sorted_vacancies[0:top_n]

    except (ValueError, TypeError):
        print("Ошибка: введите корректное число")
        return sorted_vacancies


def print_vacancies(top_vacancies: list):
    """Функция выводит в консоль вакансии из списка"""
    for vacancy in top_vacancies:
        print(vacancy)
