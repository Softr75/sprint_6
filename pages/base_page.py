from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(
            expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def click_to_element(self, some):
        self.wait.until(
            expected_conditions.element_to_be_clickable(some))
        self.driver.find_element(*some).click()

    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    def get_text_from_element(self, locator, timeout=5):
        element = WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator))
        return element.text
    
    def is_element_visible(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_element_located(locator))
            return True
        except:
            return False

    def format_locators(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)

        return method, locator
    
    def switch_to_another_window(self, driver):
        windows_list = self.driver.window_handles
        self.driver.switch_to.window(windows_list[-1])
    
    def my_drag_and_drop(self, locator_from, locator_to):
        elem_from = self.find_element_with_wait(locator_from)
        elem_to = self.find_element_with_wait(locator_to)

        self.driver.drag_and_drop(elem_from, elem_to).perform()