import pytest
import allure
from data.data import ORDER_DATA_1, ORDER_DATA_2, order_success_data
from data.config import URL_MAIN_PAGE, URL_DZEN_PAGE
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from pages.order_page import OrderPage

@allure.title('Тесты на проверку заказа самоката')
class TestOrder:

    @pytest.mark.parametrize(
            'locator, order_data',
            [
                (MainPageLocators.ORDER_BUTTON_UP,
                ORDER_DATA_1),
                (MainPageLocators.ORDER_BUTTON_DOWN,
                ORDER_DATA_2)
            ]
                            )
    
    @allure.title('Создаем заказ')
    def test_create_order(self, driver, locator, order_data):
        order_page = OrderPage(driver)
        order_page.go_to_url(URL_MAIN_PAGE)
        order_page.scroll_to_element(locator)
        order_page.click_to_element(locator)
        order_page.set_order(order_data)
        order_page.order()

        assert order_success_data in order_page.get_text_from_element(OrderPageLocators.ORDER_PLACED)

        order_page.track()
        order_page.click_scooter_logo()

        assert driver.current_url == URL_MAIN_PAGE

        order_page.click_yandex_logo()
        order_page.switch_to_another_window(driver)
        
        assert order_page.is_element_visible(OrderPageLocators.DZEN_LOGO)