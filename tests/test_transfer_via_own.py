from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
import allure
from data import Messages, PaymentsData
import time


class TestRequestForFunds:

    @allure.title('Перевод по своим счетам')
    @allure.description('Тест перевода средств между текущими счетами')
    def test_transfer_via_own_accounts(self,driver):
        AuthPage(driver).input_login()
        AuthPage(driver).input_password()
        AuthPage(driver).click_login_button()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_transfer_via_own()
        PaymentsAndTranfersPage(driver).select_transfer_from_own()    
        PaymentsAndTranfersPage(driver).select_transfer_to_own()
        PaymentsAndTranfersPage(driver).input_amount_transfer(PaymentsData.AM_03)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()       
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE
