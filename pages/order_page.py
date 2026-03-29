from selenium.webdriver.common.by import By
import random
import pytest
import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPageSamokat(BasePage):
    @allure.step ('Переход на сайт')
    def check_open_website(self):
        self.go_to_url('https://qa-scooter.praktikum-services.ru')
    @allure.step('Переход на форму заказа')
    def check_order_from_header(self):
        self.click_to_element(OrderPageLocators.ORDER_BUTTON_HEADER)
    def check_order_from_page(self):
        self.scroll_into_view(OrderPageLocators.ORDER_BUTTON_PAGE)
        self.click_to_element(OrderPageLocators.COOKIES_BUTTON)
        self.click_to_element(OrderPageLocators.ORDER_BUTTON_PAGE)
    @allure.step ('Ввод информации в поля заказа')
    def check_order_details(self):
        random_name = ['Игорь', 'Степан','Мирослав','Степан']
        self.send_keys_to_element_with_click(OrderPageLocators.NAME_FIELD, random.choice(random_name))
        random_last_name = ['Петров','Иванов','Сидоров']
        self.send_keys_to_element_with_click(OrderPageLocators.LAST_NAME_FIELD, random.choice(random_last_name))
        random_adresses = ['ул.Мира 8-32','ул.Советская 9-10','ул.Сирени 3-3','ул.Правды 1-01']
        self.send_keys_to_element_with_click(OrderPageLocators.ADRESS_FIELD, random.choice(random_adresses))
        self.send_keys_to_element_with_click(OrderPageLocators.METRO_FIELD, 'Сокольники')
        self.click_to_element(OrderPageLocators.METRO_PICK)
        phone = '+7' + str(random.randint(1000000000,9999999000))
        self.send_keys_to_element_with_click(OrderPageLocators.PHONE_FIELD, phone)
        self.click_to_element(OrderPageLocators.NEXT_BUTTON)
        self.click_to_element(OrderPageLocators.DATE_FIELD)
        self.click_to_element(OrderPageLocators.DATE_PICK)
        self.click_to_element(OrderPageLocators.DURATION_FIELD)
        self.click_to_element(OrderPageLocators.DURATION_PICK)
        self.click_to_element(OrderPageLocators.COLOR_PICK_CHECKBOX)
        self.send_keys_to_element_with_click(OrderPageLocators.COMMENT_FIELD, 'Пожалуйста, позвоните в домофон - лифт не работает')
    @allure.step ('Завершение заказа')
    def check_order_button(self):
        self.click_to_element(OrderPageLocators.ORDER_FINISH_BUTTON)
        self.click_element_after_scroll(OrderPageLocators.BUTTON_YES_ORDER)
    @allure.step ('Проверка появления модального окна')
    def check_modal_window(self):
        modal_window = self.find_element_with_wait(OrderPageLocators.MODAL_ORDER_WINDOW)
        return modal_window
    @allure.step ('Переход на страницу статуса заказа')
    def check_finalize_order(self):
        self.find_element_with_wait(OrderPageLocators.ORDER_CHECK_STATUS)
        self.click_to_element(OrderPageLocators.ORDER_CHECK_STATUS)
    @allure.step('Клик на лого Яндекса')
    def check_click_to_yandex_logo(self):
        self.click_to_element(OrderPageLocators.YANDEX_LOGO)
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step('Клик на лого Самоката')
    def check_click_to_samokat_logo(self):
        self.click_to_element(OrderPageLocators.SAMOKAT_LOGO)
    @allure.step('Переход на другую вкладку после редиректа')
    def check_switch_to_new_window(self):
        self.switch_to_different_window(OrderPageLocators.DZEN_HEADER)
        element = self.find_element_with_wait(OrderPageLocators.DZEN_HEADER)
        return element.is_displayed()
        
    def check_main_page_redirect(self):
        element = self.find_element_with_wait(OrderPageLocators.AFTER_ORDER_MAIN_PAGE_ELEMENT)
        return element.is_displayed()

    
    

