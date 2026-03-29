from selenium.webdriver.support import expected_conditions
import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10
        self.wait = WebDriverWait(self.driver, self.timeout)
    
    def go_to_url(self, url):
        self.driver.get(url)
    
    def find_element_with_wait (self, locator):
        self.wait.until (expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def find_elements_with_wait (self, locator):
        self.wait.until (expected_conditions.element_to_be_clickable(locator))
        return self.driver.find_elements(*locator)
    
    def click_to_element(self,some):
        self.wait.until(expected_conditions.element_to_be_clickable(some))
        element = self.driver.find_element(*some)
        element.click()
        

    def send_keys_to_element_with_click(self,some,info):
        self.wait.until(expected_conditions.element_to_be_clickable(some))
        element = self.driver.find_element(*some)
        element.click()
        element.send_keys(info)

    def scroll_into_view(self,locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        
    def click_element_after_scroll(self,locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].click();", element)


    def get_text_from_element(self,locator):
        return self.find_element_with_wait(locator).text
    
    def driver_wait(self):
       initial_handles_count = len(self.driver.window_handles)
       self.driver.wait.until(expected_conditions.number_of_windows_to_be(initial_handles_count + 1))
        
    
    def switch_to_different_window(self,locator):
        window_list = self.driver.window_handles
        self.driver.switch_to.window(window_list[-1])
        self.wait.until(expected_conditions.presence_of_element_located(locator))
 
    def format_locators (self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)
        return method, locator
