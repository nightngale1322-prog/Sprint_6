
import pytest
import allure
from urls import TestURL
from pages.main_page import MainPageSamokat 
from locators.main_page_locators import MainPageLocators


@allure.title ("Проверка открытия вопросов")
class TestMainPage:
    @allure.title("Открытие всех вопросов на главной странице")
    @pytest.mark.parametrize('number, url', [(0, TestURL.MAIN_PAGE_URL),
        (1, TestURL.MAIN_PAGE_URL),
        (2, TestURL.MAIN_PAGE_URL),
        (3, TestURL.MAIN_PAGE_URL),
        (4, TestURL.MAIN_PAGE_URL),
        (5, TestURL.MAIN_PAGE_URL),
        (6, TestURL.MAIN_PAGE_URL),
        (7, TestURL.MAIN_PAGE_URL)])
    def test_open_questions_success (self,driver,number, url):
        main_page = MainPageSamokat(driver)
        main_page.go_to_url(url)
        main_page.check_cookie_popup_close()
        main_page.check_scroll_to_q()
        assert main_page.check_faq(number)
        
        