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



    @allure.step('Получить несколько элементов')
    def get_some_elements(self, locator):
        return self.driver.find_elements(locator)

    @allure.step("Скролл до элемента")
    def scroll_to_element(self, locator):
        element = self.wait_visibility_of_element(*locator, global_timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)




