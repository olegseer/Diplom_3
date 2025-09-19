import allure

from pages.order_feed_page import OrderFeedPage


class TestOrderFeed:

    @allure.title('Создание заказа увеличивает счетчик за все время')
    def test_create_order_raise_all_time_counter(self, login):
        order_page = OrderFeedPage(login)
        order_page.wait_and_click_order_feed_btn()
        before_order = order_page.get_all_time_counter()
        order_page.wait_and_click_constructor_btn()
        order_page.drag_and_drop_crater_bun()
        order_page.wait_and_click_make_order_btn()
        order_page.wait_loading()
        order_page.wait_and_click_cross_close_btn()
        order_page.wait_order_id_window_closed()
        order_page.wait_and_click_order_feed_btn()
        assert order_page.get_all_time_counter() > before_order

    @allure.title('Создание заказа увеличивает счетчик за все время')
    def test_create_order_raise_today_counter(self, login):
        order_page = OrderFeedPage(login)
        order_page.wait_and_click_order_feed_btn()
        before_order = order_page.get_today_counter()
        order_page.wait_and_click_constructor_btn()
        order_page.drag_and_drop_crater_bun()
        order_page.wait_and_click_make_order_btn()
        order_page.wait_loading()
        order_page.wait_and_click_cross_close_btn()
        order_page.wait_order_id_window_closed()
        order_page.wait_and_click_order_feed_btn()
        assert order_page.get_today_counter() > before_order

    @allure.title('После создания заказа его номер появляется в разделе "В работе"')
    def test_create_order_id_displaying_in_progress_screen(self, login):
        order_page = OrderFeedPage(login)
        order_page.drag_and_drop_crater_bun()
        order_page.wait_and_click_make_order_btn()
        order_page.wait_loading()
        order_id = order_page.get_order_id()
        order_page.wait_and_click_cross_close_btn()
        order_page.wait_order_id_window_closed()
        order_page.wait_and_click_order_feed_btn()
        order_page.wait_loading()
        order_page.wait_for_order_in_progress()
        assert order_id in order_page.get_order_id_in_progress()
