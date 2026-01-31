import allure
from pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step('Заполняем первое поле')
    def set_name(self, name):
        self.add_text_to_element(OrderPageLocators.NAME, name)

    @allure.step('Заполняем второе поле')
    def set_surname(self, surname):
        self.add_text_to_element(OrderPageLocators.SURNAME, surname)

    @allure.step('Заполняем третье поле')
    def set_address(self, address):
        self.add_text_to_element(OrderPageLocators.ADDRESS, address)

    @allure.step('Заполняем четвертое поле')
    def set_metro(self, metro):        
        element = self.find_element_with_wait(OrderPageLocators.METRO_STATION)
        element.send_keys(Keys.ARROW_DOWN)
        element.send_keys(Keys.ENTER)

    @allure.step('Заполняем пятое поле')
    def set_phone(self, phone):
        self.add_text_to_element(OrderPageLocators.PHONE, phone)

    @allure.step('Заполняем шестое поле')
    def set_date(self):
        self.find_element_with_wait(OrderPageLocators.DATE).send_keys(Keys.ENTER)

    @allure.step('Заполняем седьмое поле')
    def set_rent(self):
        self.click_to_element(OrderPageLocators.RENT)
        self.click_to_element(OrderPageLocators.RENT_TERM)

    @allure.step('Заполняем восьмое поле')
    def set_colour(self):
        self.click_to_element(OrderPageLocators.BLACK)

    @allure.step('Заполняем девятое поле')
    def set_comment(self, comment):
        self.add_text_to_element(OrderPageLocators.COMMENT, comment)

    @allure.step('Переход во вторую часть заказа')
    def continue_order(self):
        self.click_to_element(OrderPageLocators.NEXT)

    @allure.step('Заполняем все поля')
    def set_order(self, order):
        self.set_name(order['name'])
        self.set_surname(order['surname'])
        self.set_address(order['address'])
        self.set_metro(order['metro'])
        self.set_phone(order['phone'])
        self.continue_order()
        self.set_date()
        self.set_rent()
        self.set_colour()
        self.set_comment(order['comment'])

    @allure.step("Подтверждение заказа")
    def order(self):
        self.click_to_element(OrderPageLocators.ORDER)
        self.click_to_element(OrderPageLocators.CONFIRMATION)

    @allure.step("Отслеживание заказа")
    def track(self):
        self.click_to_element(OrderPageLocators.SHOW_STATUS)

    @allure.step("Клик на лого самоката")
    def click_scooter_logo(self):
        self.click_to_element(OrderPageLocators.SCOOTER_LOGO)

    @allure.step("Клик на лого Яндекса")
    def click_yandex_logo(self):
        self.click_to_element(OrderPageLocators.YANDEX_LOGO)