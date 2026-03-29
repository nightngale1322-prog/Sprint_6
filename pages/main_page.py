from selenium.webdriver.common.by import By
import pytest
import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPageSamokat(BasePage):
    @allure.step('Переход на сайт')
    def check_open_website(self):
        self.go_to_url('https://qa-scooter.praktikum-services.ru')
    @allure.step ('Скролл вниз')
    def check_scroll_to_q(self):
        self.scroll_into_view(MainPageLocators.DOWNPOINTER)
    @allure.step ('Закрытие поп-апа с Cookies')
    def check_cookie_popup_close(self):
        self.click_to_element(MainPageLocators.COOKIES_BUTTON)
    @allure.step('Открытие вопроса')
    def check_open_question(self, num): 
        locator_q_formatted = self.format_locators (MainPageLocators.QUESTION, num)
        return self.click_element_after_scroll(locator_q_formatted)

    @allure.step ('Получение ответа на вопрос')
    def check_get_answers(self, num):
       locator_a_formatted = self.format_locators(MainPageLocators.ANSWER, num)
       return self.get_text_from_element(locator_a_formatted)
    
    @allure.step ('Сравниваем ответ c нужными')
    def check_faq(self,num):
        self.check_open_question(num)
        return self.check_get_answers(num)
    

    def check_answer(self, num, my_text):
        self.check_open_question(num)
        text = self.get_answer_text(num)
        return text == my_text