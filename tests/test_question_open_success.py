
import pytest
from pages.main_page import MainPageSamokat 
from locators.main_page_locators import MainPageLocators

class TestMainPage:
    @pytest.mark.parametrize('number', [0,1,2,3,4,5,6,7])
    def test_open_questions_success (self,driver,number):
        main_page = MainPageSamokat(driver)
        main_page.check_open_website()
        main_page.check_cookie_popup_close()
        main_page.check_scroll_to_q()
        assert main_page.check_faq(number)
        
        