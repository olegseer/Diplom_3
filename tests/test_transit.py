from seletools.actions import drag_and_drop

from conftest import driver
from curl import *
from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage
from selenium import webdriver

class TestTransit:

    def test_transit_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_personal_account_btn()
        main_page.wait_and_click_constructor_btn()
        assert main_page.check_current_url() == main_site

    def test_transit_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_order_feed_btn()
        assert main_page.check_current_url() == order_page

    def test_click_on_ingredient_details_show(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_crater_bun()
        assert main_page.check_ingredient_details_displaying()

    def test_click_on_close_details_btn(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_crater_bun()
        main_page.wait_and_click_close_details_btn()
        assert main_page.wait_ingredient_detail_close

    def test_counter_raise_when_add_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.drag_and_drop_crater_bun()

        main_page.wait_and_click_crater_bun()
        main_page.wait_and_click_close_details_btn()

        assert main_page.get_crater_bun_counter() == '2'


    def test_counter_(self):
        driver = webdriver.Chrome()
        driver.get(main_site)
        source = driver.find_element(*MainPageLocators.BUN_4)
        target = driver.find_element(*MainPageLocators.BASKET_2)
        drag_and_drop(driver, source, target)
        drag_and_drop(driver, source, target)
        drag_and_drop(driver, source, target)







