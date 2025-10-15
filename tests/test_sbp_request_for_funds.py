from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
from data import PaymentsData,Messages
import allure
import time

class TestRequestForFunds:

    @allure.title('Запрос на перевод из другого банка (СБП)')
    @allure.description('Запрос на входящий Перевод Me2Me из ПИР Банка')
    def test_sbp_request_for_funds(self,driver):
        AuthPage(driver).input_login()
        AuthPage(driver).input_password()
        AuthPage(driver).click_login_button()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_fps_interbank_transfer_request()
        PaymentsAndTranfersPage(driver).choose_own_bank()
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_02)
        PaymentsAndTranfersPage(driver).select_account()
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()       
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE_FPS_REQUEST
