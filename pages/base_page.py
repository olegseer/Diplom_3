import allure

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from seletools.actions import drag_and_drop
from data import global_timeout


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Дождаться невидимости элемента')
    def wait_for_element_hide(self, locator):
        WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('Подождать видимости элемента')
    def wait_visibility_of_element(self, locator):
        return WebDriverWait(self.driver, global_timeout).until(EC.visibility_of_element_located(locator))

    @allure.step('Клик на элемент')
    def wait_and_click_on_element(self, locator):
        element = self.wait_visibility_of_element(locator)
        element.click()

    @allure.step("Проверить текущий URL")
    def check_current_url(self):
        return self.driver.current_url

    @allure.step("Проверка отображения элемента")
    def check_displaying_of_element(self, locator):
        element = self.wait_visibility_of_element(locator)
        return element.is_displayed()

    @allure.step('Перетащить элемент в корзину')
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, self.driver.find_element(*source), self.driver.find_element(*target))

    @allure.step("Получить текст элемента")
    def get_text_of_element(self, locator):
        return self.wait_visibility_of_element(locator).text

    @allure.step("Заполнить поле")
    def send_keys_to_input(self, locator, keys):
        element = self.wait_visibility_of_element(locator)
        element.clear()
        element.send_keys(keys)

    @allure.step("Подождать и проверить, что атрибут элемента содержит текст")
    def wait_for_attribute(self, locator, attribute, value):
        return WebDriverWait(self.driver, global_timeout).until(
            EC.text_to_be_present_in_element_attribute(locator, attribute, value))

    @allure.step("Проверка что элемент не отображается")
    def check_element_no_displaying(self, locator):
        element = self.driver.find_element(*locator)
        return not element.is_displayed()
    