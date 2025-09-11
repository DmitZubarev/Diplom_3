import allure

from resources.pages.base_page import BasePage, Header
from resources.locators.account_locators import AccountLocators


class AccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)

    @allure.step("Кликаем на кнопку 'История заказов'")
    def click_on_order_history_button(self):
        self.click_on(AccountLocators.ACCOUNT_BUTTON_ORDER_HISTORY)

    @allure.step("Кликаем на кнопку 'Выход'")
    def click_on_logout_button(self):
        self.click_on(AccountLocators.ACCOUNT_BUTTON_LOGOUT)

    @allure.step("Получаем номер последнего заказа пользователя'")
    def get_order_number(self):
        self.wait_visibility(AccountLocators.ORDER_USER)
        return self.get_text(AccountLocators.ORDER_USER)
