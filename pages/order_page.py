import allure

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Ожидание загрузки и клик на кнопку Оформить заказ')
    def wait_and_click_make_order_btn(self):
        self.wait_and_click_on_element(OrderPageLocators.MAKE_ORDER)

    @allure.step("Получить значение счетчика Выполнено за все время")
    def get_all_time_counter(self):
        return self.wait_visibility_of_element(OrderPageLocators.ALL_TIME_COUNTER).text

    @allure.step("Получить значение счетчика Выполнено за сегодня")
    def get_today_counter(self):
        return self.wait_visibility_of_element(OrderPageLocators.TODAY_COUNTER).text

    @allure.step("Получить значение идентификатора заказа")
    def get_order_id(self):
        return self.wait_visibility_of_element(OrderPageLocators.ORDER_ID).text

    @allure.step("Получить значение id заказа в работе Ленте заказов")
    def get_order_id_in_progress(self):
        return self.wait_visibility_of_element(OrderPageLocators.ID_IN_PROGRESS).text

    @allure.step('Дождаться закрытия окна с id заказа')
    def wait_order_id_window_closed(self):
        self.wait_for_element_hide(OrderPageLocators.SUCCESS_TICK)





    @allure.step("Проверка отображения id созданного заказа")
    def check_displaying_created_order_id(self):
        element = self.wait_visibility_of_element(OrderPageLocators.ID_IN_PROGRESS)
        return element.is_displayed()

    @allure.step('Дождаться исчезновения надписи Все заказы готовы')
    def wait_orders_is_done_disappear(self):
        self.wait_for_element_hide(OrderPageLocators.ORDER_IS_DONE)

    @allure.step('Дождаться исчезновения загрузочного экрана')
    def wait_loading_screen_disappear(self):
        self.wait_for_element_hide(OrderPageLocators.LOADING_SCREEN)

    @allure.step('Получить список заказов')
    def get_order_list(self):
        return self.get_some_elements(OrderPageLocators.ID_IN_PROGRESS)
