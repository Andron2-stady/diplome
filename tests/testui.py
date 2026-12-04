import allure
import pytest
from pages.main import ProjectsPage

@pytest.mark.ui
@allure.feature("Проекты")
@allure.story("Создание проекта")
@allure.title("Успешное создание проекта")
def test_create_project_positive(driver) -> None:
    projects_page = ProjectsPage(driver)  
    title = "UI Project"

    with allure.step(f"Создать проект с названием '{title}'"):
        projects_page.create_project(title)

    with allure.step("Проверить, что открылась страница созданного проекта"):
        current_name = projects_page.get_current_project_name()
        assert title in current_name
