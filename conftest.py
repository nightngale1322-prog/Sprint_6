import pytest
from selenium import webdriver


@pytest.fixture(scope='function')
def driver():
    driver = webdriver.Firefox()
    driver.fullscreen_window()
    yield driver
    driver.quit()
