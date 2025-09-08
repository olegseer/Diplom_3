import time
from operator import contains

import allure

from pages.main_functional_page import MainPage


class TestOrder:

    @allure.step('Создание заказа увеличивает счетчик за все время')
    def test_create_order_raise_all_time_counter(self, login):
        main_page = MainPage(login)
        main_page.wait_and_click_order_feed_btn()
        before_order = main_page.get_all_time_counter()
        main_page.wait_and_click_constructor_btn()
        main_page.drag_and_drop_crater_bun()
        main_page.wait_and_click_make_order_btn()
        main_page.wait_main_page_loading()
        main_page.wait_and_click_close_details_btn()
        main_page.wait_order_id_window_closed()
        main_page.wait_and_click_order_feed_btn()
        assert main_page.get_all_time_counter() > before_order

    @allure.step('Создание заказа увеличивает счетчик за все время')
    def test_create_order_raise_today_counter(self, login):
        main_page = MainPage(login)
        main_page.wait_and_click_order_feed_btn()
        before_order = main_page.get_today_counter()
        main_page.wait_and_click_constructor_btn()
        main_page.drag_and_drop_crater_bun()
        main_page.wait_and_click_make_order_btn()
        main_page.wait_main_page_loading()
        main_page.wait_and_click_close_details_btn()
        main_page.wait_order_id_window_closed()
        main_page.wait_and_click_order_feed_btn()
        assert main_page.get_today_counter() > before_order

    @allure.step('После создания заказа его номер появляется в разделе "В работе"')
    def test_create_order_id_displaying_in_progress_screen(self, login):
        main_page = MainPage(login)
        main_page.drag_and_drop_crater_bun()
        main_page.wait_and_click_make_order_btn()
        main_page.wait_main_page_loading()
        order_id = main_page.get_order_id()
        main_page.wait_and_click_close_details_btn()
        main_page.wait_order_id_window_closed()
        main_page.wait_and_click_order_feed_btn()
        main_page.wait_main_page_loading()
        time.sleep(3)
        assert order_id in main_page.get_order_id_in_progress()
