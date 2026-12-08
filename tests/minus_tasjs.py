from uuid import uuid4
import allure
import pytest
from pages.main import ProjectsPage


@pytest.mark.ui
@allure.feature("Задачи")
@allure.story("Добавление задачи")
@allure.title("Негатив: задача с невалидным названием {task_title!r}")

def test_add_task_invalid_title_negative(driver, task_title: str) -> None:
    projects_page = ProjectsPage(driver)
    project_title = f"UI Project For Negative Task {uuid4().hex[:8]}"

    with allure.step(f"Создать проект {project_title!r}"):
        projects_page.create_project(project_title)


    tasks_before = projects_page.get_task_titles()

    with allure.step(f"Отправить форму задачи с названием {task_title!r}"):
        projects_page.add_task(task_title)

    with allure.step("Проверить: показана ошибка валидации названия задачи"):
        assert projects_page.get_task_title_error() != ""

    with allure.step("Проверить: список задач на доске не изменился"):
        assert projects_page.get_task_titles() == tasks_before

    with allure.step("Проверить: задача с пустым/пробельным названием не создана"):
        assert task_title not in projects_page.get_task_titles()

@pytest.mark.ui
@allure.feature("Задачи")
@allure.story("Добавление задачи")
@allure.title("Негатив: задача с названием длиннее 255 символов")
def test_add_task_too_long_title_negative(driver) -> None:
    projects_page = ProjectsPage(driver)
    project_title = f"UI Project For Long Task {uuid4().hex[:8]}"
    task_title = "B" * 256

    with allure.step(f"Создать проект {project_title!r}"):
        projects_page.create_project(project_title)
        assert project_title in projects_page.get_project_titles()

    tasks_before = projects_page.get_task_titles()

    with allure.step("Отправить форму задачи с названием из 256 символов"):
        projects_page.try_add_task(task_title)

    with allure.step("Проверить: показана ошибка о превышении длины"):
        assert projects_page.get_task_title_error() != ""

    with allure.step("Проверить: задача не появилась и доска не изменилась"):
        assert task_title not in projects_page.get_task_titles()
        assert projects_page.get_task_titles() == tasks_before

    with allure.step("Проверить: название обрезано до 255, а не молча сохранено"):
        assert not any(t.startswith("B" * 255) for t in projects_page.get_task_titles()), \
            "Название задачи было усечено без ошибки"

@pytest.mark.ui
@allure.feature("Задачи")
@allure.story("Добавление задачи")
@allure.title("Негатив: дубликат названия задачи в одном проекте")
def test_add_task_duplicate_title_negative(driver) -> None:
    projects_page = ProjectsPage(driver)
    project_title = f"UI Project For Duplicate Task {uuid4().hex[:8]}"
    task_title = "UI Duplicate Task"

    with allure.step(f"Создать проект {project_title!r}"):
        projects_page.create_project(project_title)
        assert project_title in projects_page.get_project_titles()

    with allure.step(f"Добавить задачу {task_title!r}"):
        projects_page.add_task(task_title)
        assert task_title in projects_page.get_task_titles(), \
            "Задача-предусловие не создана"

    with allure.step(f"Повторно отправить форму с названием {task_title!r}"):
        projects_page.try_add_task(task_title)

    with allure.step("Проверить: показана ошибка о дубликате"):
        assert projects_page.get_task_title_error() != ""

    with allure.step("Проверить: задача осталась одна"):
        assert projects_page.get_task_titles().count(task_title) == 1
