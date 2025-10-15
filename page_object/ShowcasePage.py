from page_object.BasePage import BasePage
from locators import ShowcaseLoc
import allure
import pytest

class ShowcasePage(BasePage):

    @allure.step('Кликаем по иконке "Счет"')
    def click_account_icon(self):
        self.wait_and_find_element(ShowcaseLoc.ACCOUNT_ICON)
        self.wait_and_find_element(ShowcaseLoc.ACCOUNT_ICON).click()

    @allure.step('Кликаем по кнопке "Открыть"')
    def click_button_open(self):
        self.wait_and_find_element(ShowcaseLoc.BUTTON_OPEN)
        self.wait_and_find_element(ShowcaseLoc.BUTTON_OPEN).click()

    @allure.step('Выбираем валюту')
    def choose_currency(self):
        self.wait_and_find_element(ShowcaseLoc.CHOOSE_CURRENCY)
        self.wait_and_find_element(ShowcaseLoc.CHOOSE_CURRENCY).click()
        
    @allure.step('Выбираем счёт в рублях')
    def choose_rub_currency(self):    
        self.wait_and_find_element(ShowcaseLoc.RUR_CURRENCY)
        self.wait_and_find_element(ShowcaseLoc.RUR_CURRENCY).click()

    @allure.step('Выбираем счёт в иенах')
    def choose_jpy_currency(self):
        self.wait_and_find_element(ShowcaseLoc.JPY_CURRENCY)
        self.wait_and_find_element(ShowcaseLoc.JPY_CURRENCY).click()

    @allure.step('Кликаем по иконке "Вклад"')
    def click_deposit_icon(self):
        self.wait_and_find_element(ShowcaseLoc.DEPOSIT_ICON)
        self.wait_and_find_element(ShowcaseLoc.DEPOSIT_ICON).click()

    @allure.step('Кликаем по кнопке "Открыть" на вкладах "Подвижный", "Капитал" и "Классика"')
    def click_open_deposit(self, deposit_name):
        self.wait_and_find_element(ShowcaseLoc.get_deposit_name(deposit_name)).click()

    @allure.step('Вводим сумму вклада')
    def input_amount_deposit(self, deposit_ammount):
        self.wait_and_find_element(ShowcaseLoc.AMOUNT_DEPOSIT).send_keys(deposit_ammount)

    @allure.step('Выбираем срок вклада')
    def select_deposit_term(self):
        self.wait_and_find_element(ShowcaseLoc.TERM_DEPOSIT)
        self.wait_and_find_element(ShowcaseLoc.TERM_DEPOSIT).click()

    @allure.step('Выбираем счёт с которого будут переведены деньги')
    def select_account_for_deposit(self):
        self.click_droplist(ShowcaseLoc.ACCOUNT_FOR_DEPOSIT)

    @allure.step('Нажимаем "Далее"')
    def click_button_next_deposit(self):
        self.wait_and_find_element(ShowcaseLoc.BUTTON_NEXT)
        self.wait_and_find_element(ShowcaseLoc.BUTTON_NEXT).click()

    @allure.step('Скроллим до кнопки "Далее"')
    def scroll_to_button_next(self):
        self.scroll_page(ShowcaseLoc.BUTTON_NEXT)