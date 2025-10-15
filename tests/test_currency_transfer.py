from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
from data import PaymentsData, Messages
import allure

class TestCurrencyTransfer:

    @allure.title('Валютный перевод')
    @allure.description('Перевод иен через SWIFT')
    def test_cur_transfer_without_benef(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_currency_transfer()
        PaymentsAndTranfersPage(driver).input_cur_address(PaymentsData.ADDRESS)
        PaymentsAndTranfersPage(driver).select_transfer_from()
        PaymentsAndTranfersPage(driver).input_transfer_details(PaymentsData.TRANSFER_DETAILS)
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_07)
        PaymentsAndTranfersPage(driver).select_expenses_transfer()
        PaymentsAndTranfersPage(driver).input_name_of_person_or_organisation(PaymentsData.FIO_CUR)
        PaymentsAndTranfersPage(driver).select_confirm_not_business()
        PaymentsAndTranfersPage(driver).input_country()
        PaymentsAndTranfersPage(driver).input_city(PaymentsData.CITY)
        PaymentsAndTranfersPage(driver).input_address(PaymentsData.ADDRESS_RCPT)
        PaymentsAndTranfersPage(driver).input_recepient_account(PaymentsData.ACCOUNT_NUMBER)
        PaymentsAndTranfersPage(driver).input_swift(PaymentsData.SWIFT)
        PaymentsAndTranfersPage(driver).input_country_of_bank()
        PaymentsAndTranfersPage(driver).input_rcpt_bank_account(PaymentsData.ACCOUNT_NUMBER)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next() 
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE