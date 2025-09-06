import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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

    @allure.step("Скролл до элемента")
    def scroll_to_element(self, locator):
        element = self.wait_visibility_of_element(*locator, global_timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Заполнить поле")
    def send_keys_to_input(self, locator, keys):
        element = self.wait_visibility_of_element(*locator, global_timeout)
        element.clear()
        element.send_keys(keys)


