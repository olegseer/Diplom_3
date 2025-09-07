import allure

from pages.main_page import MainPage


class TestOrder:

    @allure.step('Создание заказа увеличивает счетчик за все время')
    def test_create_order_raise_all_time_counter(self, login):
        #driver = login
        main_page = MainPage(login)
        main_page.drag_and_drop_crater_bun()
