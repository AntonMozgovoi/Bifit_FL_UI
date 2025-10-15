from page_object.BasePage import BasePage
from locators import MainPageLoc
import allure
import time



class MainPage(BasePage):
        
    @allure.step('Проверка перехода на главную страницу интернет-банка (отображения блока продуктов)')
    def check_display_element(self):
        self.wait_and_find_element(MainPageLoc.PRODUCTS)
        
    @allure.step('Клик по "Платежи и переводы"')
    def click_payments_and_transfers_button(self):
        self.wait_and_find_element(MainPageLoc.PAYMENT_AND_TRANSFERS_BUTTON)
        self.wait_and_find_element(MainPageLoc.PAYMENT_AND_TRANSFERS_BUTTON).click()

    @allure.step('Клик по "Витрина"')
    def click_showcase_button(self):
        self.wait_and_find_element(MainPageLoc.SHOWCASE_BUTTON)
        self.wait_and_find_element(MainPageLoc.SHOWCASE_BUTTON).click()

    @allure.step('Клик по вкладке "Счета"')
    def click_accounts_tab(self):
        self.wait_and_find_element(MainPageLoc.ACCOUNTS_TAB)
        self.wait_and_find_element(MainPageLoc.ACCOUNTS_TAB).click()

    @allure.step('Клик по блоку нового продукты')
    def click_new_product(self):
        self.wait_and_find_element(MainPageLoc.NEW_PRODUCT)
        self.wait_and_find_element(MainPageLoc.NEW_PRODUCT).click()

    @allure.step('Клик по блоку "Открыть счёт"')
    def click_new_product(self):
        self.wait_and_find_element(MainPageLoc.NEW_PRODUCT)
        self.wait_and_find_element(MainPageLoc.NEW_PRODUCT).click()
        self.wait_and_find_element(MainPageLoc.OPEN_ACCOUNT)
        self.wait_and_find_element(MainPageLoc.OPEN_ACCOUNT).click()
        

        

