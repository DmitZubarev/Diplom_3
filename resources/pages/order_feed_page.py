import allure

from resources.pages.base_page import BasePage, Header
from resources.locators.order_feed_locators import OrderFeedLocators


class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)

    @allure.step("Кликаем на заказ в ленте заказов")
    def click_on_order(self):
        self.click_on(OrderFeedLocators.ORDER)

    @allure.step("Проверяем наличие заказа пользователя в ленте заказов")
    def check_order_in_feed(self, order_id):
        return self.wait_visibility(OrderFeedLocators.get_order_id(order_id))

    @allure.step("Получаем количество заказов")
    def get_order_counter(self, locator):
        self.wait_visibility(locator)
        return self.get_text(locator)

    @allure.step("Получаем заказ в работе")
    def get_order_in_work(self):
        self.wait_visibility(OrderFeedLocators.ORDER_IN_WORK)
        return self.get_text(OrderFeedLocators.ORDER_IN_WORK).lstrip("0")
