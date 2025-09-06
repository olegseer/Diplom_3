from pages.main_page import MainPage


class TestTransit:

    def test_transit_click_on_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.main_page_loading_wait()
        main_page.wait_and_click_personal_account_btn()
        main_page.wait_and_click_constructor_btn()
