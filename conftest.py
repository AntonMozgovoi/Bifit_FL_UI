from data import TestData
import pytest
from selenium import webdriver


@pytest.fixture(scope='function')
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--ignore-ssl-errors')
    browser = webdriver.Chrome(options=options)
    browser.maximize_window()
    browser.get(TestData.URL)
    
    yield browser
    browser.quit()
