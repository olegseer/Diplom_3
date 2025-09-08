import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from curl import *
from data import Credentials
from selenium import webdriver

from locators.main_functional_page_locators import MainPageLocators
from pages.auth_page import AuthPage


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.get(main_site)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get(main_site)
    yield driver
    driver.quit()


@pytest.fixture
def login(driver):
    auth_page = AuthPage(driver)
    auth_page.auth(Credentials.email, Credentials.password)
    auth_page.wait_for_element_hide(MainPageLocators.OVERLAY)
    return driver
