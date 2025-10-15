import time
from page_object.BasePage import BasePage
from locators import PaymentsAndTransfersLoc
from data import PaymentsData
import allure

class PaymentsAndTranfersPage(BasePage):

    # ---------------------------------- Меню платежей ---------------------------------------------
    @allure.step('Клик по "Быстрый перевод (СБП)"')
    def click_fps_button(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_TRANSFER)
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_TRANSFER).click()

    @allure.step('Клик по "Запрос на перевод из другого банка (СБП)"')
    def click_fps_interbank_transfer_request(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_INTERBANK_REQUEST)
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_INTERBANK_REQUEST).click()

    @allure.step('Клик по "Перевод по своим счетам"')
    def click_transfer_via_own(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_VIA_OWN)
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_VIA_OWN).click()

    @allure.step('Клик по "Перевод клиенту банка"')
    def click_transfer_to_other_customer(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_TO_OTHER_CUSTOMER)
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_TO_OTHER_CUSTOMER).click()

    @allure.step('Клик по "Рублевый перевод"')
    def click_ruble_transfer(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.RUBLE_TRANSFER)
        self.wait_and_find_element(PaymentsAndTransfersLoc.RUBLE_TRANSFER).click()

    @allure.step('Клик по "Валютный перевод"')
    def click_currency_transfer(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.CURRENCY_TRANSFER)
        self.wait_and_find_element(PaymentsAndTransfersLoc.CURRENCY_TRANSFER).click()

    @allure.step('Клик по "Обмен валюты"')
    def click_currency_exchange(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.CURRENCY_EXCHANGE)
        self.wait_and_find_element(PaymentsAndTransfersLoc.CURRENCY_EXCHANGE).click()
    # ---------------------------------- Меню платежей ---------------------------------------------

    # ---------------------------- СБП --------------------------------------
    @allure.step('В поле "Списать с" Выбираем из списка счёт для списания ')
    def select_account(self):
        self.click_droplist(PaymentsAndTransfersLoc.FPS_CLIENT_ACCOUNT)

    @allure.step('В поле "Сумма" вводим значение')
    def input_amount(self, amount):
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_AMOUNT).send_keys(amount)

    @allure.step('В поле "Сумма" вводим значение')
    def input_amount_transfer(self, amount):
        self.wait_and_find_element(PaymentsAndTransfersLoc.DEBIT_AMOUNT).send_keys(amount)

    @allure.step('В поле "Номер телефона получателя" вводим значение')
    def input_recepient_phone(self, number):
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_PHONE).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_PHONE).send_keys(number)

    @allure.step('В поле "Банк получателя" из списка выбираем ПИР Банк')
    def choose_beneficiary_bank(self):
        time.sleep(3)
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_BENEFICIARY_BANK)
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_BENEFICIARY_BANK).click()

        self.wait_and_find_element(PaymentsAndTransfersLoc.PIR_BANK)
        self.wait_and_find_element(PaymentsAndTransfersLoc.PIR_BANK).click()

    @allure.step('Выбираем чекбокс "Принимаю тарифы банка по СБП"')
    def click_accept_bank_tariffs(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_ACCEPT_CHECKBOX)
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_ACCEPT_CHECKBOX).click()

    @allure.step('Кликаем по кнопке "Далее"')
    def click_button_next(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.BUTTON_NEXT).click()
    
    @allure.step('Кликаем по кнопке "Отправить в банк"')
    def click_button_send_to_the_bank(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.BUTTON_SEND).click()

    @allure.step('В поле "Из банка" из списка выбираем "Пир Банк"')
    def choose_own_bank(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_OWN_BANK)
        self.wait_and_find_element(PaymentsAndTransfersLoc.FPS_OWN_BANK).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.PIR_BANK)
        self.wait_and_find_element(PaymentsAndTransfersLoc.PIR_BANK).click()

    @allure.step('В поле "Комментарии" вводим текст')
    def input_comments(self, comment):
        self.wait_and_find_element(PaymentsAndTransfersLoc.COMMENTS).send_keys(comment)

    @allure.step('Получаем текст сообщения о платеже')
    def check_success_message(self):
        element = self.wait_and_find_element(PaymentsAndTransfersLoc.SUCCESS_PAYMENT_MESSAGE)
        return element.text

# ----------------------------   Заявление на перевод по своим счетам --------------------------------------

    @allure.step('В поле "Списать с" из списка выбираем счёт для списания')
    def select_transfer_from_own(self):
        self.click_droplist(PaymentsAndTransfersLoc.TRANSFER_FROM_LIST_OWN)

    @allure.step('В поле "Зачислить на" из списка выбираем счёт для зачисления')
    def select_transfer_to_own(self):
        self.click_droplist_double_down(PaymentsAndTransfersLoc.TRANSFER_TO_LIST_OWN)

# -----------------------------------------  Перевод клиенту банка -------------------------------------------

    @allure.step('В поле "Сумма" вводим значение')
    def input_amount(self, amount):
        self.wait_and_find_element(PaymentsAndTransfersLoc.AMOUNT).send_keys(amount)

    @allure.step('В поле "Номер счета получателя" вводим значение')
    def input_benef_account_number(self, number):
        self.wait_and_find_element(PaymentsAndTransfersLoc.BENEF_ACCOUNT_NUMBER).send_keys(number)

    @allure.step('В поле "Вид перевода" выбираем радиобатон "по номеру телефона"')
    def select_by_phone_number(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_TYPE).click()

    @allure.step('В поле "Номер телефона получателя" вводим значение')
    def input_benef_phone_number(self, phone):
        self.wait_and_find_element(PaymentsAndTransfersLoc.BENEF_PHONE_NUMBER).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.BENEF_PHONE_NUMBER).send_keys(phone)

# ---------------------------------------------  Рублевый перевод ------------------------------------------------

    def select_rub_transfer_from(self):
        self.click_droplist(PaymentsAndTransfersLoc.RUB_CLIENT_ACCOUNT)
    
    def click_add_to_payment_details(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.ADD_TO_PAYMENTS).click()

    def input_name_of_person_or_organisation(self, value_fio):
        self.wait_and_find_element(PaymentsAndTransfersLoc.NAME_OD_PERSON_OR_ORGANISATION).send_keys(value_fio)
    
    def input_recepient_account(self, account):
        self.wait_and_find_element(PaymentsAndTransfersLoc.RECEPIENT_ACCOUNT).send_keys(account)

    def input_bank_bic(self, bic):
        self.wait_and_find_element(PaymentsAndTransfersLoc.BANK_BIC).send_keys(bic)

    def input_recepient_inn(self, inn):
        self.wait_and_find_element(PaymentsAndTransfersLoc.RECEPIENT_INN).send_keys(inn)

    def input_recepient_kpp(self, kpp):
        self.wait_and_find_element(PaymentsAndTransfersLoc.RECEPIENT_KPP).send_keys(kpp)

    def input_kbk(self,kbk):
        self.wait_and_find_element(PaymentsAndTransfersLoc.KBK).send_keys(kbk)
    
    def input_okato(self, okato):
        self.wait_and_find_element(PaymentsAndTransfersLoc.OKATO).send_keys(okato)

    def input_uin(self, uin):
        self.wait_and_find_element(PaymentsAndTransfersLoc.UIN).send_keys(uin)


# ---------------------------------------------  Валютный перевод ------------------------------------------------

    @allure.step('Вводим адрес')
    def input_cur_address(self, address):
        self.wait_and_find_element(PaymentsAndTransfersLoc.CUR_ADDRESS).send_keys(address)

    @allure.step('Кликаем полю "Списать с" и выбираем счёт в иенах')
    def select_transfer_from(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_FROM_LIST).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.CURRENCY_JAP).click()

    @allure.step('Заполняем поле "Назначение перевода"')
    def input_transfer_details(self, value):
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_DETAILS).send_keys(value)

    @allure.step('Из списка "Расходы по переводу" выбираем значение "За счёт бенефициара"')
    def select_expenses_transfer(self):
        self.click_droplist(PaymentsAndTransfersLoc.EXPENSES_DROPLIST)

    @allure.step('Кликаеи чекбокс "Подтверждаю, что перевод не связан с предпринимательской деятельностью"')
    def select_confirm_not_business(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.CONFIRM_NOT_BUSINESS).click()

    @allure.step('Выбираем страну получателя из справочника')
    def input_country(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.GUID).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.NAME_IN_RUSSIAN).send_keys("РОССИЯ")
        self.wait_and_find_element(PaymentsAndTransfersLoc.BUTTON_FIND).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.RUSSIA_ITEM).click()
    
    @allure.step('Заполняем поле "Город"')
    def input_city(self, city):
        self.wait_and_find_element(PaymentsAndTransfersLoc.CITY_RCPT).send_keys(city)

    @allure.step('Заполняем поле "Адрес"')
    def input_address(self, address):
        self.wait_and_find_element(PaymentsAndTransfersLoc.ADDRESS_RCPT).send_keys(address)

    @allure.step('Заполняем поле "SWIFT"')
    def input_swift(self, swift):
        self.wait_and_find_element(PaymentsAndTransfersLoc.SWIFT).send_keys(swift)

    @allure.step('Выбираем страну банка из справочника')
    def input_country_of_bank(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.GUID_BANK).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.NAME_IN_RUSSIAN).clear()
        self.wait_and_find_element(PaymentsAndTransfersLoc.NAME_IN_RUSSIAN).send_keys("ЯПОНИЯ")
        self.wait_and_find_element(PaymentsAndTransfersLoc.BUTTON_FIND).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.JAPAN_ITEM).click()

    @allure.step('Заполняем поле "Номер счёта" в блоке "Банк получателя"')
    def input_rcpt_bank_account(self, account):
        self.wait_and_find_element(PaymentsAndTransfersLoc.RCPT_BANK_ACCOUNT).send_keys(account) 

    
# ---------------------------------------------  Обмен валюты ------------------------------------------------

    @allure.step('Кликаем полю "Списать с" и выбираем счёт в рублях')
    def select_transfer_from_exchange(self):
        self.click_droplist(PaymentsAndTransfersLoc.TRANSFER_FROM_EXCHANGE)

    @allure.step('Заполняем поле "Сумма списания"')
    def input_debit_amount(self, debitamount):
        self.wait_and_find_element(PaymentsAndTransfersLoc.DEBIT_AMOUNT)
        self.wait_and_find_element(PaymentsAndTransfersLoc.DEBIT_AMOUNT).send_keys(debitamount)

    @allure.step('Кликаем полю "Зачислить на" и выбираем счёт в иенах')
    def select_transfer_to_exchange(self):
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_TO_EXCHANGE)
        self.wait_and_find_element(PaymentsAndTransfersLoc.TRANSFER_TO_EXCHANGE).click()
        self.wait_and_find_element(PaymentsAndTransfersLoc.CURRENCY_JAP_EXCH).click()