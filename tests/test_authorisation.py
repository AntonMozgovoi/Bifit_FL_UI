from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from data import Messages
import allure
import time


class TestAuthorisation:

    @allure.title('Позитивный тест авторизации')
    @allure.description('Авторизация с верным логином и паролем')
    def test_positive_auth(self,driver):
        AuthPage(driver).input_login()
        AuthPage(driver).input_password()
        AuthPage(driver).click_login_button()
        MainPage(driver).check_display_element()

    @allure.title('Негативный тест авторизации')
    @allure.description('Авторизация с невалидным логином и паролем')
    def test_neg_auth_wrong_login(self, driver):
        AuthPage(driver).input_wrong_login()
        AuthPage(driver).input_password()
        AuthPage(driver).click_login_button()
        AuthPage(driver).check_error_message()
        error_message = AuthPage(driver).check_error_message()
        assert error_message == Messages.UNSUCCESS_AUTH_MESSAGE

    @allure.title('Негативный тест авторизации')
    @allure.description('Авторизация с верным логином и неверным паролем')
    def test_neg_auth_wrong_password(self, driver):
        AuthPage(driver).input_login()
        AuthPage(driver).input_wrong_password()
        AuthPage(driver).click_login_button()
        AuthPage(driver).check_error_message()
        error_message = AuthPage(driver).check_error_message()
        assert error_message == Messages.UNSUCCESS_AUTH_MESSAGE
         
