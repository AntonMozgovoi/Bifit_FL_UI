from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
from data import Messages, PaymentsData
import allure

class TestCurrencyExchange:

    @allure.title('Обмен валюты')
    @allure.description('Обмен рублей на иены')
    def test_cur_exchange_rub_jpy(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_currency_exchange()
        PaymentsAndTranfersPage(driver).select_transfer_from_exchange()
        PaymentsAndTranfersPage(driver).select_transfer_to_exchange()
        PaymentsAndTranfersPage(driver).input_debit_amount(PaymentsData.AM_10)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next() 
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE
