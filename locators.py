from selenium.webdriver.common.by import By

class AuthPageLoc:
     LOGIN_FIELD = (By.CSS_SELECTOR, '[placeholder="Логин"]')
     PASSWORD_FIELD = (By.CSS_SELECTOR, '[placeholder="Пароль"]')
     BUTTON_LOGIN = (By.XPATH, '//*[@type="submit" and @value="Войти"]')
     ERROR_LOGIN_MESSAGE = (By.XPATH, '//*[@class="loginForm-error"]')
class MainPageLoc:
     # Кнопки главного меню
     MAIN_BUTTON = (By.XPATH,'//*[@id="menuLine"]/a[1]')
     PAYMENT_AND_TRANSFERS_BUTTON = (By.XPATH,'//*[@id="menuLine"]/a[2]')
     HISTORY_BUTTON = (By.XPATH,'//*[@id="menuLine"]/a[3]')
     SHOWCASE_BUTTON = (By.XPATH,'//*[@id="menuLine"]/a[4]')
     ADDITIONAL_DOCUMENTS_BUTTON = (By.XPATH,'//*[@id="menuLine"]/a[5]')
     # Блок продукты
     PRODUCTS = (By.XPATH,'//*[@id="tabs_form"]')           # блок продуктов  (используется для проверки прехода на главную страницу)
     ACCOUNTS_TAB = (By.XPATH,'//*[@class="hasDisabledHandler" and text()="Счета"]')
     NEW_PRODUCT = (By.XPATH, '//*[@class="newProduct"]')
     OPEN_ACCOUNT = (By.XPATH, '//*[@class="newSingle-product newSingle-product icon-account-open"]')
     # Страница платежей
class PaymentsAndTransfersLoc:

#-------------------------------------- Меню платежей -------------------------------------------------------------------------          
     FPS_TRANSFER = (By.XPATH,'//*[@title="Быстрый перевод (СБП)"]')
     FPS_INTERBANK_REQUEST = (By.XPATH,'//*[@title="Запрос на перевод из другого банка (СБП)"]')
     TRANSFER_VIA_OWN = (By.XPATH,'//*[@title="Перевод по своим счетам"]')
     TRANSFER_TO_OTHER_CUSTOMER = (By.XPATH,'//*[@title="Перевод клиенту банка"]')
     RUBLE_TRANSFER = (By.XPATH, '//*[@title="Рублевый перевод"]')
     CURRENCY_TRANSFER = (By.XPATH, '//*[@title="Валютный перевод"]')
     CURRENCY_EXCHANGE = (By.XPATH, '//*[@title="Обмен валюты"]')
#-------------------------------------- Меню платежей -------------------------------------------------------------------------      
     # СБП
     FPS_CLIENT_ACCOUNT = (By.XPATH,'//*[contains(@id,"dropdown_CLIENT_ACCOUNT")]')
     FPS_AMOUNT = (By.XPATH,'//*[@id="AMOUNT"]')
     FPS_PHONE = (By.XPATH,'//input[@id="RCPT_ID:phone"]')
     FPS_BENEFICIARY_BANK = (By.XPATH,'//*[@id="RCPT_BANK_SBP_MEMBER_ID:selected_bank"]')
     PIR_BANK = (By.XPATH,'//*[@class = "result-item search-result hasDisabledHandler"][1]')
     FPS_ACCEPT_CHECKBOX = (By.XPATH,'//*[@id="agreement:AGREEMENT"]/span[1]/label/span')
     COMMENTS = (By.ID, 'DETAILS:text_area_with_converter')

     
     BUTTON_NEXT = (By.XPATH,'//*[contains(@class,"defaultSubmit") and @value="Далее"]')
     BUTTON_SEND = (By.XPATH, '//*[@value = "Отправить в банк"]')
     
     # Запрос на перевод из другого банка (СБП)
     FPS_OWN_BANK = (By.XPATH,'//*[@id="PAYER_BANK_SBP_MEMBER_ID:search_input"]')
     SUCCESS_PAYMENT_MESSAGE = (By.XPATH, '//*[@class = "icon icon-success"]')

     # Перевод по своим счетам

     TRANSFER_FROM_LIST_OWN = (By.XPATH, '//*[@id="dropdown_DEBIT_CURRENCY"]')
     TRANSFER_TO_LIST_OWN = (By.XPATH, '//*[@id="dropdown_CREDIT_CURRENCY"]')

     # Перевод клиенту банка

     AMOUNT = (By.ID, 'AMOUNT')
     BENEF_ACCOUNT_NUMBER = (By.ID, 'RCPT_ACCOUNT_NUMBER')
     TRANSFER_TYPE = (By.XPATH,'//*[@id="TYPE"]/tbody/tr/td[2]/label[1]')
     BENEF_PHONE_NUMBER = (By.ID, 'RCPT_PHONE_NUMBER:phone')

     # Рублевый перевод

     RUB_CLIENT_ACCOUNT = (By.XPATH,'//*[contains(@id,"dropdown_PAYER_ACCOUNT")]') 
     ADD_TO_PAYMENTS = (By.ID, 'ADD_NDS_LINK')
     NAME_OD_PERSON_OR_ORGANISATION = (By.ID, 'RCPT_NAME')
     RECEPIENT_ACCOUNT = (By.ID, 'RCPT_ACCOUNT')
     BANK_BIC = (By.ID, 'RCPT_BANK_BIC')
     RECEPIENT_INN = (By.ID, 'RCPT_INN')
     RECEPIENT_KPP = (By.ID, 'RCPT_KPP')
     KBK = (By.ID, 'CHARGE_KBK')
     OKATO = (By.ID, 'CHARGE_OKATO')
     UIN = (By.ID, 'CODE')

     # Валютный пеевод

     CUR_ADDRESS = (By.ID, 'ADDRESS')
     TRANSFER_FROM_LIST = (By.ID,'dropdown_CLN_ACCOUNT')
     CURRENCY_JAP = (By.XPATH, '//a[@data-value = "3"]/descendant::*[@class="icon-currency-symbol-jpy"]')
     TRANSFER_DETAILS = (By.ID,'PAYMENT_DETAILS:text_area')
     EXPENSES_DROPLIST = (By.ID, 'dropdown_commissionTypeCombo')
     CONFIRM_NOT_BUSINESS = (By.XPATH, '//*[@id="transfer_details"]/tbody/tr[8]/td[2]/label/span')
     RCPT_COUNTRY = (By.ID, 'RCPT_COUNTRY')
     GUID = (By.XPATH, '//*[@id="j_id_5w_3g:j_id_5w_3g"]')
     NAME_IN_RUSSIAN = (By.ID, 'REFERENCE:COUNTRIES_REF_SEARCH_FORM:countryName')
     BUTTON_FIND = (By.XPATH, '//*[contains(@id,"REFERENCE:COUNTRIES_REF_SEARCH_FORM:") and @value = "Найти"]')
     RUSSIA_ITEM = (By.XPATH, '//*[contains(@id,"REFERENCE:COUNTRIES_REF_DATA_FORM:") and text() = "РОССИЯ"]')
     CITY_RCPT = (By.ID, 'RCPT_CITY')
     ADDRESS_RCPT = (By.ID, 'RCPT_ADDR')
     SWIFT = (By.ID, 'RCPT_BNK_BIC')
     RCPT_BANK_ACCOUNT = (By.ID, 'RCPT_BNK_ACCOUNT')
     GUID_BANK = (By.ID, 'j_id_5w_4u:j_id_5w_4u')
     JAPAN_ITEM = (By.XPATH, '//*[contains(@id,"REFERENCE:COUNTRIES_REF_DATA_FORM:") and text() = "JAPAN"]')

     # Обмен валюты

     TRANSFER_FROM_EXCHANGE = (By.ID, 'dropdown_DEBIT_CURRENCY')
     DEBIT_AMOUNT = (By.XPATH, '//*[@id="AMOUNT"]/input')
     TRANSFER_TO_EXCHANGE = (By.ID, 'dropdown_CREDIT_CURRENCY')
     CURRENCY_JAP_EXCH = (By.XPATH, '//*[@id="dropdown_CREDIT_CURRENCY"]/div-tag[2]/a[4]/div-tag/div-tag[1]/span-tag[1]')

class ShowcaseLoc:
     
     ACCOUNT_ICON = (By.XPATH, '//*[@class="showcase-icon-account hasDisabledHandler" and text()="Счет"]')
     BUTTON_OPEN = (By.XPATH, '//*[contains(@class,"btn btn-primary") and text()="Открыть"]')
     CHOOSE_CURRENCY = (By.XPATH, '//*[@class="select-text" and text()="Выберите валюту"]')
     RUR_CURRENCY = (By.XPATH, '//*[@data-value = "RUR"]')
     JPY_CURRENCY = (By.XPATH, '//*[@data-value = "JPY"]')

     DEPOSIT_ICON = (By.XPATH, '//*[@class="showcase-icon-deposit hasDisabledHandler" and text()="Вклад"]')


     #------------------------------------------------ Депозиты-------------------------------------------------
     # Метод формирования XPATH локатора для трёх видов депозитов
     @staticmethod
     def get_deposit_name(deposit_name):
          return By.XPATH, f"//*[@name='{deposit_name}']"
     
     AMOUNT_DEPOSIT = (By. XPATH, '//input[@name= "AMOUNT"]')
     TERM_DEPOSIT = (By.XPATH, '//*[@id="RATE_ID"]/tbody/tr[1]/td/label[1]/span')
     ACCOUNT_FOR_DEPOSIT = (By.XPATH, '//*[@class="custom-select currencyRateRefreshInitiator selectAccountOrCard"]')
     BUTTON_NEXT = (By.XPATH, '//*[@id="j_id_5w_1sw:nextBtn"]')
     