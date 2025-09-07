import allure
import pytest

from resources.pages.order_feed_page import OrderFeedPage
from resources.pages.constructor_page import ConstructorPage
from resources.pages.account_page import AccountPage
import resources.constants.pages_urls as url
from resources.locators.order_feed_locators import OrderFeedLocators as locator


@allure.suite("Проверки ленты заказов")
class TestOrderFeed:

    @allure.title("Вызов модального окна деталей заказа")
    def test_open_order_details(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_page(url.ORDER_FEED_PAGE)
        order_feed_page.click_on_order()
        assert order_feed_page.check_displaying(locator.ORDER_DETAIL_POP_UP), \
            "модальное окно деталей заказа не открылось"

    @allure.title("Отображение заказа пользователя в ленте заказов")
    def test_display_user_order_in_feed(self, driver, login_user):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.BASE_URL)
        constructor_page.place_order()
        constructor_page.header.click_on_account_button()
        account_page = AccountPage(driver)
        account_page.click_on_order_history_button()
        order_number = account_page.get_order_number()
        account_page.header.click_on_feed_button()
        order_feed_page = OrderFeedPage(driver)
        assert order_feed_page.check_order_in_feed(order_number), "заказ пользователя отсутствует в ленте заказов"

    @allure.title("Изменение счетчика '{counter}' после оформления заказа")
    @pytest.mark.parametrize("counter, locator", [("Выполнено за все время", locator.ORDERS_ALL_TIME),
                                                       ("Выполнено за сегодня", locator.ORDERS_TODAY)],
                             ids=["за всё время", "за сегодня"])
    def test_counter_all_order_on_feed(self, driver, login_user, counter, locator):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_page(url.ORDER_FEED_PAGE)
        count_before = order_feed_page.get_order_counter(locator)
        order_feed_page.header.click_on_constructor_button()
        constructor_page = ConstructorPage(driver)
        constructor_page.place_order()
        constructor_page.header.click_on_feed_button()
        assert order_feed_page.get_order_counter(locator) > count_before, \
            f"количество заказов '{counter}' не увеличилось"

    @allure.title("Отображение заказа пользователя в разделе 'В работе'")
    def test_display_user_order_in_progress_section(self, driver, login_user):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.BASE_URL)
        order_number = constructor_page.place_order()
        constructor_page.header.click_on_feed_button()
        order_feed_page = OrderFeedPage(driver)
        assert order_feed_page.get_order_in_work() == order_number, \
            "заказ пользователя отсутствует в разделе 'В работе'"
