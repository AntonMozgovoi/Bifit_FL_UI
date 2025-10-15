from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.ShowcasePage import ShowcasePage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
from data import Messages, PaymentsData
import time
import allure

class TestOpenAccount:

    @allure.title("Открытие текущего счёта в рублях")
    @allure.description("Открываем счёт в рублях через витрину")
    def test_open_ruble_account(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_showcase_button()
        ShowcasePage(driver).click_account_icon()
        ShowcasePage(driver).click_button_open()
        ShowcasePage(driver).choose_currency()
        ShowcasePage(driver).choose_rub_currency()
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE  

    @allure.title("Открытие текущего счёта в иенах")
    @allure.description("Открываем счёт в иенах через витрину")
    def test_open_jpy_account(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_showcase_button()
        ShowcasePage(driver).click_account_icon()
        ShowcasePage(driver).click_button_open()
        ShowcasePage(driver).choose_currency()
        ShowcasePage(driver).choose_jpy_currency()
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE  

    @allure.title("Открытие текущего счёта в рублях")
    @allure.description("Открываем счёт в иенах через меню продуктов")
    def test_open_account_from_prod(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_accounts_tab()
        MainPage(driver).click_new_product()
        ShowcasePage(driver).click_button_open()
        ShowcasePage(driver).choose_currency()
        ShowcasePage(driver).choose_rub_currency()
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE  
