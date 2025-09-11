import allure

from resources.pages.base_page import BasePage, Header
from resources.locators.account_locators import AccountLocators


class RecoverPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)

    @allure.step("Кликаем по кнопке 'Восстановить пароль'")
    def click_on_link_recover_button(self):
        self.click_on(AccountLocators.LINK_RECOVER_PASSWORD)

    @allure.step("Заполняем поле 'Email'")
    def set_email(self, value):
        self.send_keys_to_input(AccountLocators.FIELD_EMAIL, value)

    @allure.step("Кликаем по кнопке 'Восстановить'")
    def click_on_recover_button(self):
        self.click_on(AccountLocators.BUTTON_RECOVER)

    @allure.step("Заполняем поле 'Пароль'")
    def set_password(self, value):
        self.send_keys_to_input(AccountLocators.FIELD_PASSWORD, value)

    @allure.step("Кликаем по кнопке видимости пароля")
    def click_on_show_pass_button(self):
        self.click_on(AccountLocators.BUTTON_EYE_PASSWORD)
