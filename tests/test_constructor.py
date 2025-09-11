import allure

from resources.pages.constructor_page import ConstructorPage
import resources.constants.pages_urls as url
from resources.locators.constructor_locators import ConstructorLocators as locator


@allure.suite("Проверки конструктора заказов")
class TestConstructorPage:

    @allure.title("Переход в конструктор заказов")
    def test_follow_constructor(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.ORDER_FEED_PAGE)
        constructor_page.header.click_on_constructor_button()
        assert constructor_page.check_url() == f"{url.BASE_URL}/", "не перешли в конструктор заказов"

    @allure.title("Переход в ленту заказов")
    def test_follow_feed(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.BASE_URL)
        constructor_page.header.click_on_feed_button()
        assert constructor_page.check_url() == url.ORDER_FEED_PAGE, "не перешли в ленту заказов"

    @allure.title("Вызов модального окна ингредиента")
    def test_ingredient_popup_open(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.BASE_URL)
        constructor_page.click_on_ingredient()
        assert constructor_page.check_displaying(locator.INGREDIENT_POP_UP), "модальное окно ингредиента не открылось"

    @allure.title("Закрытие модального окна ингредиента")
    def test_ingredient_popup_close(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.BASE_URL)
        constructor_page.click_on_ingredient()
        constructor_page.click_on_ingredient_popup_close_button()
        assert "Modal_modal_opened__3ISw4" not in constructor_page.get_attribute(locator.INGREDIENT_POP_UP, "class"), \
            "модальное окно ингредиента не закрылось"

    @allure.title("Изменение счетчика ингредиента после добавления в корзину")
    def test_ingredient_counter(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.BASE_URL)
        before_counter = int(constructor_page.get_ingredient_counter())
        constructor_page.add_ingredient_to_basket()
        after_counter = int(constructor_page.get_ingredient_counter())
        assert before_counter < after_counter, "счетчик ингредиента не увеличился"

    @allure.title("Оформление заказа авторизованным пользователем")
    def test_order_create_by_user(self, driver, login_user):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(url.BASE_URL)
        constructor_page.header.waiting_overlay()
        constructor_page.add_ingredient_to_basket()
        constructor_page.click_on_order_place_button()
        assert constructor_page.check_displaying(locator.ORDER_CONFIRM_POP_UP), "модальное окно заказа не открылось"
