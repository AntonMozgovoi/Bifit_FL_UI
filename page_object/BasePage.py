from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from  selenium.webdriver.common.keys import Keys

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def wait_and_find_element(self, locator):     # прогрузка элемента и его нахождение
        try:
            return  WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))
        except TimeoutException:
            raise AssertionError(f"Не могу найти элемент по локатору:{locator}")
        
    def click_droplist(self, locator):
        element = self.wait_and_find_element(locator)
        ActionChains(self.driver).move_to_element(element).click().key_down(Keys.ARROW_DOWN).key_down(Keys.ENTER).perform()

    def click_droplist_double_down(self, locator):
        element = self.wait_and_find_element(locator)
        ActionChains(self.driver).move_to_element(element).click().key_down(Keys.ARROW_DOWN).key_down(Keys.ARROW_DOWN).key_down(Keys.ENTER).perform()

    def scroll_page(self, locator):
        element = self.wait_and_find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

