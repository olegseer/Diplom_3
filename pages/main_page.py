import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Дождаться загрузки страницы')
    def wait_main_page_loading(self):
        self.wait_for_element_hide(MainPageLocators.OVERLAY)

    @allure.step('Ожидание загрузки и клик на кнопку Личный Кабинет')
    def wait_and_click_personal_account_btn(self):
        self.wait_and_click_on_element(MainPageLocators.ACCOUNT_BTN)

    @allure.step('Ожидание загрузки и клик на кнопку Конструктор')
    def wait_and_click_constructor_btn(self):
        self.wait_and_click_on_element(MainPageLocators.CONSTRUCTOR_BTN)

    @allure.step('Ожидание загрузки и клик на кнопку Лента Заказов')
    def wait_and_click_order_feed_btn(self):
        self.wait_and_click_on_element(MainPageLocators.ORDER_FEED_BTN)

    @allure.step('Ожидание загрузки и клик Краторную булку')
    def wait_and_click_crater_bun(self):
        self.wait_and_click_on_element(MainPageLocators.CRATER_BUN)

    @allure.step("Проверка отображения деталей окна ингредиента")
    def check_ingredient_details_displaying(self):
        return self.check_displaying_of_element(MainPageLocators.INGREDIENT_DETAILS)

    @allure.step('Ожидание загрузки и клик на крестик')
    def wait_and_click_close_details_btn(self):
        self.wait_and_click_on_element(MainPageLocators.CLOSE_DETAILS_BTN)

    @allure.step("Ожидание закрытия окна деталей ингредиента")
    def wait_ingredient_detail_close(self):
        self.wait_for_element_hide(MainPageLocators.INGREDIENT_DETAILS)

    @allure.step('Перетащить Кратерную булку в корзину')
    def drag_and_drop_crater_bun(self):
        self.drag_and_drop_element(MainPageLocators.CRATER_BUN, MainPageLocators.CONSTRUCTOR_BASKET)

    @allure.step("Получить значение счетчика кратерной булки")
    def get_crater_bun_counter(self):
        return self.wait_visibility_of_element(MainPageLocators.CRATER_BUN_COUNTER).text





    # для второго задания
    @allure.step('Ожидание загрузки и клик на кнопку Оформить заказ')
    def wait_and_click_make_order_btn(self):
        self.wait_and_click_on_element(MainPageLocators.MAKE_ORDER)

    @allure.step("Получить значение счетчика Выполнено за все время")
    def get_all_time_counter(self):
        return self.wait_visibility_of_element(MainPageLocators.ALL_TIME_COUNTER).text

    @allure.step("Получить значение счетчика Выполнено за сегодня")
    def get_today_counter(self):
        return self.wait_visibility_of_element(MainPageLocators.TODAY_COUNTER).text

    @allure.step("Получить значение идентификатора заказа")
    def get_order_id(self):
        return self.wait_visibility_of_element(MainPageLocators.ORDER_ID).text

    @allure.step("Получить значение идентификатора заказа в работе")
    def get_order_id_in_progress(self):
        return self.wait_visibility_of_element(MainPageLocators.ID_IN_PROGRESS).text

    @allure.step('Дождаться закрытия окна с идентификатором заказа')
    def wait_order_id_window_closed(self):
        self.wait_for_element_hide(MainPageLocators.SUCCESS_TICK)

    @allure.step('Дождаться исчезновения надписи Все заказы готовы')
    def wait_orders_is_done_disappear(self):
        self.wait_for_element_hide(MainPageLocators.ORDER_IS_DONE)

