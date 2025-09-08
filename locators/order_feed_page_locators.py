from selenium.webdriver.common.by import By


class OrderPageLocators:

    MAKE_ORDER = [By.XPATH, '//button[text()="Оформить заказ"]']  # кнопка "Оформить заказ"
    ALL_TIME_COUNTER = [By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p']  # счетчик Выполнено за сегодня
    TODAY_COUNTER = [By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p']  # счетчик Выполнено за все время
    SUCCESS_TICK = [By.XPATH, '//img[@alt ="tick animation"]']  # галочка в окне с id заказа
    ORDER_ID = [By.XPATH, '//h2[@class="Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8"]']  # id заказа в окне Ваш заказ начали готовить
    ID_IN_PROGRESS = [By.XPATH, '//ul[@class="OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi"]/li']  # id заказа в Ленте заказов в работе
    LOADING_SCREEN = [By.XPATH, '//div[text()="Загрузка..."]']  # экран загрузки
    ORDER_IS_DONE = [By.XPATH, '//li[text()="Все текущие заказы готовы!"]']  # надпись Все текущие заказы готовы
    ORDER_FEED_BTN = [By.XPATH, '//p[text()="Лента Заказов"]']  # кнопка "Лента Заказов"
    CONSTRUCTOR_BTN = [By.XPATH, '//p[text()="Конструктор"]']  # кнопка "Конструктор"
    CONSTRUCTOR_BASKET = [By.XPATH, '//section[@class="BurgerConstructor_basket__29Cd7 mt-25 "]']  # конструктор корзина
    CRATER_BUN = [By.XPATH, '//a[contains(@href, "/61c0c5a71d1f82001bdaaa6c")]']  # "Краторная булка"
    OVERLAY = [By.XPATH, '//img[@alt ="loading animation"]']  # загрузочный оверлей
    CROSS_CLOSE_BTN = [By.XPATH, '//button[@class="Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK"]']  # крестик для закрытия окон


