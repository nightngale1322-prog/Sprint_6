from selenium.webdriver.common.by import By

class MainPageLocators:
    DOWNPOINTER = By.ID,'accordion__heading-0'
    ANSWER = By.XPATH, './/div/div[@id="accordion__panel-{}"]'
    QUESTION = By.XPATH, './/div/div[@id="accordion__heading-{}"]'
    COOKIES_BUTTON = By.CLASS_NAME, 'App_CookieButton__3cvqF'
    
  
    