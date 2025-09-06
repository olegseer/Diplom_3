import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Дождаться загрузки страницы')
    def main_page_loading_wait(self):
        self.wait_for_element_hide(MainPageLocators.OVERLAY)

    @allure.step('Ожидание загрузки и клик на кнопку Личный Кабинет')
    def wait_and_click_personal_account_btn(self):
        self.wait_and_click_on_element(MainPageLocators.ACCOUNT_BTN)

    @allure.step('Ожидание загрузки и клик на кнопку Конструктор')
    def wait_and_click_constructor_btn(self):
        self.wait_and_click_on_element(MainPageLocators.CONSTRUCTOR_BTN)
