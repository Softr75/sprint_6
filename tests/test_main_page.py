import pytest
import allure
from data.config import URL_MAIN_PAGE
from data.data import answers_data

@allure.title('Тесты на проверку вопросов')
class TestFAQ:

    @pytest.mark.parametrize('num',
        [0, 1, 2, 3, 4, 5, 6, 7]
    )

    @allure.title('Проверка вопросов')
    def test_faq_answers(driver, num, main_page):
        main_page.go_to_url(URL_MAIN_PAGE)

        assert (main_page.check_question_and_answer(
            num) == answers_data[num])