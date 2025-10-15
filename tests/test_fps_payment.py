from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
from data import PaymentsData,Messages
import allure


class TestPayment:

    @allure.title('Бысрый перевод (СБП)')
    @allure.description('Исходящий Перевод C2C в ПИР Банк')
    def test_fps_payment(self,driver):
        AuthPage(driver).input_login()
        AuthPage(driver).input_password()
        AuthPage(driver).click_login_button()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_fps_button()
        PaymentsAndTranfersPage(driver).select_account()
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_01)
        PaymentsAndTranfersPage(driver).input_recepient_phone(PaymentsData.FPS_PHONE)
        PaymentsAndTranfersPage(driver).input_comments(PaymentsData.COMMENT)
        PaymentsAndTranfersPage(driver).choose_beneficiary_bank()
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE_FPS
