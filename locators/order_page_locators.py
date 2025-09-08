from selenium.webdriver.common.by import By


class OrderPageLocators:

    MAKE_ORDER = [By.XPATH, '//button[text()="Оформить заказ"]']  # кнопка "Оформить заказ"
    ALL_TIME_COUNTER = [By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p']  # счетчик Выполнено за сегодня
    TODAY_COUNTER = [By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p']  # счетчик Выполнено за все время
    SUCCESS_TICK = [By.XPATH, '//img[@alt ="tick animation"]']  # галочка в окне с id заказа
    ORDER_ID = [By.XPATH, '//h2[@class="Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8"]']
    ID_IN_PROGRESS = [By.XPATH, '//ul[@class="OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi"]/li']
    LOADING_SCREEN = [By.XPATH, '//div[text()="Загрузка..."]']
    ORDER_IS_DONE = [By.XPATH, '//li[text()="Все текущие заказы готовы!"]']