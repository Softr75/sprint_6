import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):

    @allure.step('Клик на вопрос')
    def click_question(self, num):
        question_formatted = self.format_locators(MainPageLocators.QUESTION, num)
        self.scroll_to_element(MainPageLocators.QUESTION_TO_SCROLL)
        self.click_to_element(question_formatted)

    @allure.step('Получение ответа на вопрос')
    def get_answer_text(self, num):
        answer_formatted = self.format_locators(MainPageLocators.ANSWER, num)
        return self.get_text_from_element(answer_formatted)
    
    @allure.step('Проверяем ответ')
    def check_question_and_answer(self, num):
        self.click_question(num)
        return self.get_answer_text(num)
    
    @allure.step('Проверяем ответ')
    def check_answer(self, num, my_text):
        self.click_question(num)
        text = self.get_answer_text(num)
        return text == my_text

    @allure.step('Клик на лого')    
    def click_to_logo(self):
        self.click_to_element(MainPageLocators.LOGO)
