from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
import allure
from data import Messages, PaymentsData

class TestTransferToOtherCustomer:

    @allure.title('Перевод клиенту банка по номеру счёта')
    @allure.description('Перевод клиенту банка по номеру счёта, находящемуся в АБС')
    def test_transfer_by_account_number(self,driver):
        AuthPage(driver).input_login()
        AuthPage(driver).input_password()
        AuthPage(driver).click_login_button()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_transfer_to_other_customer()
        PaymentsAndTranfersPage(driver).select_account()  
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_04)
        PaymentsAndTranfersPage(driver).input_benef_account_number(PaymentsData.CUSTOMER_ACCOUNT)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()       
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert  message == Messages.SUCCESS_MESSAGE

    @allure.title('Перевод клиенту банка по номеру телефона')
    @allure.description('Перевод клиенту банка по номеру телефона, находящемуся в АБС')
    def test_transfer_by_telephone_number(self,driver):
        AuthPage(driver).input_login()
        AuthPage(driver).input_password()
        AuthPage(driver).click_login_button()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_transfer_to_other_customer()
        PaymentsAndTranfersPage(driver).select_account()  
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_05)
        PaymentsAndTranfersPage(driver).select_by_phone_number()
        PaymentsAndTranfersPage(driver).input_benef_phone_number(PaymentsData.CUSTOMER_PHONE)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()       
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert  message == Messages.SUCCESS_MESSAGE
