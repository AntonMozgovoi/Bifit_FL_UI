from page_object.AuthPage import AuthPage
from page_object.MainPage import MainPage
from page_object.ShowcasePage import ShowcasePage
from page_object.PaymentsAndTransfersPage import PaymentsAndTranfersPage
from data import Messages, PaymentsData, GetDepositName
import time
import allure
import pytest
from locators import ShowcaseLoc

class TestOpenDeposit:

    @allure.title("Открытие вклада 'Классический'")
    @allure.description("Открываем вклад в рублях через витрину")
    @pytest.mark.parametrize(GetDepositName.parameter, GetDepositName.value)
    def test_open_deposit_classic(self, driver, BUTTON_OPEN, AMMOUNT):
        AuthPage(driver).auth_flow()
        MainPage(driver).click_showcase_button()
        ShowcasePage(driver).click_deposit_icon()
        ShowcasePage(driver).click_open_deposit(BUTTON_OPEN)
        ShowcasePage(driver).input_amount_deposit(AMMOUNT)
        ShowcasePage(driver).select_deposit_term()
        ShowcasePage(driver).select_account_for_deposit()
        PaymentsAndTranfersPage(driver).click_accept_bank_tariffs()
        PaymentsAndTranfersPage(driver).click_button_next()
        ShowcasePage(driver).scroll_to_button_next()
        ShowcasePage(driver).click_button_next_deposit()
        PaymentsAndTranfersPage(driver).click_button_send_to_the_bank()    
        message = PaymentsAndTranfersPage(driver).check_success_message()
        assert message == Messages.SUCCESS_MESSAGE  