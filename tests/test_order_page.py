import pytest
import allure
from urls import TestURL
from pages.order_page import OrderPageSamokat

class TestOrderPage:
    @pytest.mark.parametrize('url', [TestURL.MAIN_PAGE_URL])
    @allure.title ("Заказ самоката через кнопку в шапке")
    def test_order_from_header_and_popup_success(self,driver,url):
        order_page = OrderPageSamokat(driver)
        order_page.go_to_url(url)
        order_page.check_order_from_header()
        order_page.check_order_details()
        order_page.check_order_button()
        assert order_page.check_modal_window()
    
    @pytest.mark.parametrize('url', [TestURL.MAIN_PAGE_URL])
    @allure.title("Заказ самоката через кнопку внизу страницы")
    def test_order_from_page_and_popup_success(self,driver, url):
        order_page = OrderPageSamokat(driver)
        order_page.go_to_url(url)
        order_page.check_order_from_page()
        order_page.check_order_details()
        order_page.check_order_button()
        assert order_page.check_modal_window()

    @pytest.mark.parametrize('url', [TestURL.MAIN_PAGE_URL])
    @allure.title("Проверка редиректа на Дзен при клике на логотип Яндекса")
    def test_order_redirect_to_dzen(self,driver, url):
        order_page = OrderPageSamokat(driver)
        order_page.go_to_url(url)
        order_page.check_order_from_header()
        order_page.check_order_details()
        order_page.check_order_button()
        order_page.check_finalize_order()
        order_page.check_click_to_yandex_logo()
        assert order_page.check_switch_to_new_window()

    @pytest.mark.parametrize('url', [TestURL.MAIN_PAGE_URL])    
    @allure.title("Проверка редиректа на главную страницу при клике на логотип Самоката")
    def test_order_redirect_to_main_page(self,driver, url):
        order_page = OrderPageSamokat(driver)
        order_page.go_to_url(url)
        order_page.check_order_from_header()
        order_page.check_order_details()
        order_page.check_order_button()
        order_page.check_finalize_order()
        order_page.check_click_to_samokat_logo()
        assert order_page.check_main_page_redirect()
        