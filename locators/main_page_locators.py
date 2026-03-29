from selenium.webdriver.common.by import By

class MainPageLocators:
    DOWNPOINTER = By.ID,'accordion__heading-0'
    ANSWER = By.XPATH, './/div/div[@id="accordion__panel-{}"]'
    QUESTION = By.XPATH, './/div/div[@id="accordion__heading-{}"]'
    COOKIES_BUTTON = By.CLASS_NAME, 'App_CookieButton__3cvqF'
    Q_1 = By.LINK_TEXT,"Сколько это стоит? И как оплатить?"
    Q_2 = By.LINK_TEXT,"Хочу сразу несколько самокатов! Так можно?"
    Q_3 = By.LINK_TEXT,"Как рассчитывается время аренды?"
    Q_4 = By.LINK_TEXT,"Можно ли заказать самокат прямо на сегодня?"
    Q_5 = By.LINK_TEXT,"Можно ли продлить заказ или вернуть самокат раньше?"
    Q_6 = By.LINK_TEXT,"Вы привозите зарядку вместе с самокатом?"
    Q_7 = By.LINK_TEXT,"Можно ли отменить заказ?"
    Q_8 = By.LINK_TEXT,"Я жизу за МКАДом, привезёте?"
  
    