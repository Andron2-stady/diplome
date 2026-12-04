import pytest
from selenium import webdriver
from pages.auth import AuthPage
@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    auth = AuthPage(driver)
    auth.open()
    auth.send_login()
    auth.click_button()
    yield driver  # Передаем драйвер в тест

    # Проверить перед закрытием
    driver.quit()
