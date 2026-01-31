from selenium.webdriver.common.by import By

class OrderPageLocators:
    NAME = (By.XPATH, ".//*[contains(@class, 'Input_Input__1iN_Z Input_Responsible__1jDKN') and contains(@placeholder, '* Имя')]")
    SURNAME = (By.XPATH, ".//*[contains(@class, 'Input_Input__1iN_Z Input_Responsible__1jDKN') and contains(@placeholder, '* Фамилия')]")
    ADDRESS = (By.XPATH, ".//*[contains(@class, 'Input_Input__1iN_Z Input_Responsible__1jDKN') and contains(@placeholder, '* Адрес: куда привезти заказ')]")
    METRO_STATION = (By.XPATH, ".//input[contains(@class, 'select-search__input') and contains(@placeholder, '* Станция метро')]")
    PHONE = (By.XPATH, ".//*[contains(@class, 'Input_Input__1iN_Z Input_Responsible__1jDKN') and contains(@placeholder, '* Телефон: на него позвонит курьер')]")

    NEXT = (By.XPATH, ".//button[contains(@class, 'Button_Button__ra12g Button_Middle__1CSJM') and contains(text(), 'Далее')]")
    DATE = (By.XPATH, ".//*[contains(@class, 'Input_Input__1iN_Z Input_Responsible__1jDKN') and contains(@placeholder, '* Когда привезти самокат')]")
    RENT = (By.XPATH, ".//*[@class='Dropdown-placeholder']")
    RENT_TERM = (By.XPATH, ".//*[@class='Dropdown-option' and text()='сутки']")
    BLACK = (By.ID, 'black')
    COMMENT = (By.XPATH, ".//*[contains(@class, 'Input_Input__1iN_Z Input_Responsible__1jDKN') and contains(@placeholder, 'Комментарий для курьера')]")

    ORDER = (By.XPATH, ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    CONFIRMATION = (By.XPATH, ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Да']")
    ORDER_PLACED = (By.XPATH, ".//*[@class='Order_ModalHeader__3FDaJ' and text()='Заказ оформлен']")
    SHOW_STATUS = (By.XPATH, ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Посмотреть статус']")
    YANDEX_LOGO = (By.XPATH, ".//*[@class='Header_LogoYandex__3TSOI']")
    SCOOTER_LOGO = (By.XPATH, ".//*[@class='Header_LogoScooter__3lsAR']")
    DZEN_LOGO = (By.CSS_SELECTOR, "svg[class*='dzen-layout--desktop-base-header__logo-2H dzen-layout--desktop-base-header__isMorda-2n']")