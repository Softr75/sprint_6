from selenium.webdriver.common.by import By

class MainPageLocators:
    QUESTION = (By.XPATH, ".//*[@aria-controls='accordion__panel-{}']")
    ANSWER = (By.XPATH, ".//*[@aria-labelledby='accordion__heading-{}']")
    QUESTION_TO_SCROLL = (By.XPATH, ".//*[@aria-controls='accordion__panel-7']")
    ORDER_BUTTON_UP = (By.XPATH, ".//button[@class='Button_Button__ra12g' and text()='Заказать']")
    ORDER_BUTTON_DOWN = (By.XPATH, ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    