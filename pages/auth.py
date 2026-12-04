from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os
import pytest
from dotenv import load_dotenv


load_dotenv()



class AuthPage:



    SUBMIT = (By.XPATH, "//div[text()='Войти']")
    URL = "https://ru.yougile.com/team/"

    def __init__(self, driver: WebDriver) -> None:
        """
        Конструктор класса AuthPage.
        Передаёт в webdriver url страницы авторизации.

        :param driver: webdriver — объект драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 30)

    def open(self) -> None:
        self.driver.get(self.URL)


    def send_login(self) -> None:
        """
        Вводит логин и пароль в форму авторизации.
        """
        login = os.getenv("YOUGILE_EMAIL")
        password = os.getenv("YOUGILE_PASSWORD")
        if not login or not password:
            pytest.exit("ОШИБКА: YOUGILE_EMAIL или YOUGILE_PASSWORD не заданы.")
        print(f"DEBUG: Логин: {login}")
        print(f"DEBUG: Пароль: {password}")

        self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, '[type="email"]'))
        )

        self.driver.find_element(By.CSS_SELECTOR, '[type="email"]').send_keys(
            login
        )
        self.driver.find_element(
            By.CSS_SELECTOR, '[type="password"]'
        ).send_keys(password)

    def click_button(self):
        self.driver.find_element(*(self.SUBMIT)).click()