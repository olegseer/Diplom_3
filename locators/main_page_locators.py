from selenium.webdriver.common.by import By


class MainPageLocators:

    ACCOUNT_BTN = [By.XPATH, '//p[text()="Личный Кабинет"]']  # кнопка "Личный Кабинет"
    OVERLAY = [By.XPATH, '//img[@alt ="loading animation"]']  # загрузочный оверлей
    CONSTRUCTOR_BTN = [By.XPATH, '//p[text()="Конструктор"]']  # кнопка "Конструктор"

    STELLAR_LOGO = [By.XPATH, '//div[@class="AppHeader_header__logo__2D0X2"]']  # кнопка "Stellar Burger"

    SIGN_IN_ACC_BTN = [By.XPATH, '//button[text()="Войти в аккаунт"]']  # кнопка "Войти в аккаунт"
    MAKE_ORDER = [By.XPATH, '//button[text()="Оформить заказ"]']  # кнопка "Оформить заказ"