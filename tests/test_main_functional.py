import allure

from conftest import driver
from curl import *
from pages.main_functional_page import MainPage


class TestMainFunctional:

    @allure.title('Переход по клику на Конструктор открывает раздел Конструктор')
    def test_transit_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_personal_account_btn()
        main_page.wait_and_click_constructor_btn()
        assert main_page.check_current_url() == main_site

    @allure.title('Переход по клику на раздел Лента заказов')
    def test_transit_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_order_feed_btn()
        assert main_page.check_current_url() == order_page

    @allure.title('При нажатии на ингредиент, появляется окно с деталями')
    def test_click_on_ingredient_details_show(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_crater_bun()
        assert main_page.check_ingredient_details_displaying()

    @allure.title('Всплывающее окно закрывается кликом по крестику')
    def test_click_on_cross_close_btn(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.wait_and_click_crater_bun()
        main_page.wait_and_click_close_details_btn()
        main_page.wait_ingredient_detail_close()
        assert main_page.check_ingredient_window_is_closed()

    @allure.title('Счетчик ингредиента растет, при добавлении его в заказ')
    def test_counter_raise_when_add_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_loading()
        main_page.drag_and_drop_crater_bun()
        assert main_page.get_crater_bun_counter() == '2'
