from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
from data import PaymentsData, Messages
import time
import allure

class TestRubleTransfer:

    @allure.title('Рублевый перевод ФЛ')
    @allure.description('Перевод физическому лицу по номеру счёта')
    def test_ruble_transfer_to_fl(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_ruble_transfer()
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_06)
        PaymentsAndTranfersPage(driver).select_rub_transfer_from()
        PaymentsAndTranfersPage(driver).click_add_to_payment_details()
        PaymentsAndTranfersPage(driver).input_name_of_person_or_organisation(PaymentsData.FIO)
        PaymentsAndTranfersPage(driver).input_recepient_account(PaymentsData.FL_ACC)
        PaymentsAndTranfersPage(driver).input_bank_bic(PaymentsData.FL_BIC)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next() 
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE

    @allure.title('Рублевый перевод ЮЛ')
    @allure.description('Перевод юридическому лицу по номеру счёта')
    def test_ruble_transfer_to_ul(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_ruble_transfer()
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_07)
        PaymentsAndTranfersPage(driver).select_rub_transfer_from()
        PaymentsAndTranfersPage(driver).click_add_to_payment_details()
        PaymentsAndTranfersPage(driver).input_name_of_person_or_organisation(PaymentsData.UL_NAME)
        PaymentsAndTranfersPage(driver).input_recepient_inn(PaymentsData.UL_INN)
        PaymentsAndTranfersPage(driver).input_recepient_account(PaymentsData.UL_ACCOUNT)
        PaymentsAndTranfersPage(driver).input_bank_bic(PaymentsData.UL_BIC)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next() 
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE

    @allure.title('Бюджетный платёж')
    @allure.description('Бюджетный платёж по реквизитам (оплата налога)')
    def test_budget_payment(self, driver):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_payments_and_transfers_button()
        PaymentsAndTranfersPage(driver).click_ruble_transfer()
        PaymentsAndTranfersPage(driver).input_amount(PaymentsData.AM_08)
        PaymentsAndTranfersPage(driver).select_rub_transfer_from()
        PaymentsAndTranfersPage(driver).click_add_to_payment_details()
        PaymentsAndTranfersPage(driver).input_name_of_person_or_organisation(PaymentsData.BUDG_ORG_NAME)
        PaymentsAndTranfersPage(driver).input_recepient_inn(PaymentsData.BUDG_INN)
        PaymentsAndTranfersPage(driver).input_recepient_kpp(PaymentsData.BUDG_KPP)
        PaymentsAndTranfersPage(driver).input_recepient_account(PaymentsData.BUDG_ACC)
        PaymentsAndTranfersPage(driver).input_bank_bic(PaymentsData.BUDG_BIC)
        PaymentsAndTranfersPage(driver).input_uin(PaymentsData.BUDG_UIN)
        PaymentsAndTranfersPage(driver).input_kbk(PaymentsData.BUDG_KBK)
        PaymentsAndTranfersPage(driver).input_okato(PaymentsData.BUDG_OKATO)
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next() 
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE
        time.sleep(5)