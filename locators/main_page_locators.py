from selenium.webdriver.common.by import By


class MainPageLocators:

    ACCOUNT_BTN = [By.XPATH, '//p[text()="Личный Кабинет"]']  # кнопка "Личный Кабинет"
    OVERLAY = [By.XPATH, '//img[@alt ="loading animation"]']  # загрузочный оверлей
    CONSTRUCTOR_BTN = [By.XPATH, '//p[text()="Конструктор"]']  # кнопка "Конструктор"
    ORDER_FEED_BTN = [By.XPATH, '//p[text()="Лента Заказов"]']  # кнопка "Лента Заказов"

    CRATER_BUN = [By.XPATH, '//a[contains(@href, "/61c0c5a71d1f82001bdaaa6c")]']  # "Краторная булка"
    INGREDIENT_DETAILS = [By.XPATH, '//h2[text()="Детали ингредиента"]/../..']  # окно "Детали ингредиента"
    CLOSE_DETAILS_BTN = [By.XPATH, '//button[@class="Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK"]']  # крестик для закрытия деталей ингредиентов

    CONSTRUCTOR_BASKET = [By.XPATH, '//section[@class="BurgerConstructor_basket__29Cd7 mt-25 "]']  # конструктор корзина
    CRATER_BUN_COUNTER = [By.XPATH, '//img[@alt="Краторная булка N-200i"]/preceding-sibling::div/p']  # счетчик Краторных булок

    BASKET_2 = [By.XPATH, '//ul[@class="BurgerConstructor_basket__list__l9dp_"]']
    BUN_3 = [By.XPATH, '//p[text()="Краторная булка N-200i"]']






    # для второго задания
    MAKE_ORDER = [By.XPATH, '//button[text()="Оформить заказ"]']  # кнопка "Оформить заказ"
    ALL_TIME_COUNTER = [By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p']  # счетчик Выполнено за сегодня
    TODAY_COUNTER = [By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p']  # счетчик Выполнено за все время
    SUCCESS_TICK = [By.XPATH, '//img[@alt ="tick animation"]']
    ORDER_ID = [By.XPATH, '//h2[@class="Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8"]']
    ID_IN_PROGRESS = [By.XPATH, '//ul[@class="OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi"]/li']
    ORDER_IS_DONE = [By.XPATH, '//li[text()="Все текущие заказы готовы!"]']




