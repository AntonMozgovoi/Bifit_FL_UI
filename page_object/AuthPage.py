from page_object.BasePage import BasePage
from locators import AuthPageLoc
from data import TestData
import allure


class AuthPage(BasePage):

    @allure.step('Ввод верного логина')
    def input_login(self):
        self.wait_and_find_element(AuthPageLoc.LOGIN_FIELD)
        self.wait_and_find_element(AuthPageLoc.LOGIN_FIELD).send_keys(TestData.LOGIN)

    @allure.step('Ввод верного пароля')
    def input_password(self):
        self.wait_and_find_element(AuthPageLoc.PASSWORD_FIELD)
        self.wait_and_find_element(AuthPageLoc.PASSWORD_FIELD).send_keys(TestData.PASSWORD)
    
    @allure.step('Клик по кнопке "Войти"')
    def click_login_button(self):
        self.wait_and_find_element(AuthPageLoc.BUTTON_LOGIN)
        self.wait_and_find_element(AuthPageLoc.BUTTON_LOGIN).click()

    @allure.step('Ввод неверного логина')
    def input_wrong_login(self):
        self.wait_and_find_element(AuthPageLoc.LOGIN_FIELD)
        self.wait_and_find_element(AuthPageLoc.LOGIN_FIELD).send_keys(TestData.WRONG_LOGIN)

    @allure.step('Ввод неверного пароля')
    def input_wrong_password(self):
        self.wait_and_find_element(AuthPageLoc.PASSWORD_FIELD)
        self.wait_and_find_element(AuthPageLoc.PASSWORD_FIELD).send_keys(TestData.WRONG_PASSWORD)

    @allure.step('Проверка сообщения об ошибке')
    def check_error_message(self):
        element = self.wait_and_find_element(AuthPageLoc.ERROR_LOGIN_MESSAGE)
        return element.text
    
    def auth_flow(self):
        self.wait_and_find_element(AuthPageLoc.LOGIN_FIELD)
        self.wait_and_find_element(AuthPageLoc.LOGIN_FIELD).send_keys(TestData.LOGIN)
        self.wait_and_find_element(AuthPageLoc.PASSWORD_FIELD)
        self.wait_and_find_element(AuthPageLoc.PASSWORD_FIELD).send_keys(TestData.PASSWORD)
        self.wait_and_find_element(AuthPageLoc.BUTTON_LOGIN)
        self.wait_and_find_element(AuthPageLoc.BUTTON_LOGIN).click()