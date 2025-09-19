from selenium.webdriver.common.by import By


class AuthPageLocators:

    EMAIL = [By.XPATH, '//div[label[contains(text(),"Email")]]//input']  # поле ввода почты
    PASSWORD = [By.XPATH, '//input[@name="Пароль"]']  # поле ввода пароля
    SIGN_BTN = [By.XPATH, '//button[text()="Войти"]']  # кнопка "Войти"
