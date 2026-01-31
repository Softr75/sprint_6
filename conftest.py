import pytest
from selenium import webdriver
from data.config import URL_ORDER_PAGE
from pages.main_page import MainPage
from pages.order_page import OrderPage

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    return page

@pytest.fixture
def order_page(driver):
    page = OrderPage(driver)
    page.go_to_url(URL_ORDER_PAGE)
    return page