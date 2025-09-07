import allure

from curl import login_page
from locators.auth_page_locators import AuthPageLocators
from pages.base_page import BasePage


class AuthPage(BasePage):

    @allure.step('Авторизация')
    def auth(self, email, password):
        self.driver.get(login_page)
        self.send_keys_to_input(AuthPageLocators.EMAIL, email)
        self.send_keys_to_input(AuthPageLocators.PASSWORD, password)
        self.wait_and_click_on_element(AuthPageLocators.SIGN_BTN)

