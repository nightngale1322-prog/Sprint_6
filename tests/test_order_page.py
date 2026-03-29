import pytest
from pages.order_page import OrderPageSamokat

class TestOrderPage:
    def test_order_from_header_and_popup_success(self,driver):
        order_page = OrderPageSamokat(driver)
        order_page.check_open_website()
        order_page.check_order_from_header()
        order_page.check_order_details()
        order_page.check_order_button()
        assert order_page.check_modal_window()

    def test_order_from_page_and_popup_success(self,driver):
        order_page = OrderPageSamokat(driver)
        order_page.check_open_website()
        order_page.check_order_from_page()
        order_page.check_order_details()
        order_page.check_order_button()
        assert order_page.check_modal_window()

    def test_order_redirect_to_dzen(self,driver):
        order_page = OrderPageSamokat(driver)
        initial_url = order_page.check_open_website()
        order_page.check_order_from_header()
        order_page.check_order_details()
        order_page.check_order_button()
        order_page.check_finalize_order()
        new_url = order_page.check_click_to_yandex_logo()
        assert order_page.check_switch_to_new_window()
        

    def test_order_redirect_to_main_page(self,driver):
        order_page = OrderPageSamokat(driver)
        order_page.check_open_website()
        order_page.check_order_from_header()
        order_page.check_order_details()
        order_page.check_order_button()
        order_page.check_finalize_order()
        order_page.check_click_to_samokat_logo()
        assert order_page.check_main_page_redirect()
        