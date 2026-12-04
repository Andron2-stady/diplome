from typing import List, Tuple

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProjectsPage:
    
    ADD_PROJECT_LINK = (
        By.XPATH, "//span[contains(text(),'Добавить проект')]"
    )
    ADD_PROJECT_CARD = (
        By.CSS_SELECTOR, "[data-testid='add-project-card']"
    )
    PROJECT_WITH_TASKS_OPTION = (
        By.CSS_SELECTOR,
        "[data-testid='menu-item-add-default-project']",
    )
    PROJECT_TITLE_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='Введите название проекта…']",
    )
    SUBMIT_PROJECT_BUTTON = (
        By.XPATH,
        "//div[@role='button']"
        "[.//div[contains(text(),'Добавить проект с задачами')]]",
    )

    PROJECT_NAME_HEADER = (
        By.CSS_SELECTOR, "[data-testid='project-name-upper-panel']"
    )

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу проектов.

        :param driver: экземпляр веб-драйвера Selenium
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    def _click(self, locator: Tuple[str, str]) -> WebElement:
        """
        Дожидается кликабельности элемента и кликает по нему 
        :param locator: локатор элемента (By, значение)
        :return: найденный элемент
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)
        return element

    def create_project(self, title: str) -> None:
        """
        Создаёт новый проект

        :param title: название проекта
        """
        self._click(self.ADD_PROJECT_LINK)
        self._click(self.ADD_PROJECT_CARD)
        self._click(self.PROJECT_WITH_TASKS_OPTION)
        title_input = self.wait.until(
            EC.visibility_of_element_located(self.PROJECT_TITLE_INPUT)
        )
        title_input.send_keys(title)
        self._click(self.SUBMIT_PROJECT_BUTTON)
    def get_current_project_name(self) -> str:
        """
        Возвращает название проекта из шапки страницы, на которую
        Yougile перенаправляет сразу после создания проекта.

        :return: название текущего открытого проекта
        """
        header = self.wait.until(
            EC.visibility_of_element_located(self.PROJECT_NAME_HEADER)
        )
        return header.text
