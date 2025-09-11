import allure

from resources.pages.account_page import AccountPage
import resources.constants.pages_urls as url


@allure.suite("Проверки личного кабинета")
class TestAccountPage:

    @allure.title("Переход в личный кабинет")
    def test_follow_account(self, driver, login_user):
        account_page = AccountPage(driver)
        account_page.open_page(url.BASE_URL)
        account_page.header.click_on_account_button()
        assert account_page.check_url() == url.PROFILE_PAGE, "не перешли в личный кабинет"

    @allure.title("Переход в историю заказов")
    def test_follow_order_history(self, driver, login_user):
        account_page = AccountPage(driver)
        account_page.open_page(url.BASE_URL)
        account_page.header.click_on_account_button()
        account_page.click_on_order_history_button()
        assert account_page.check_url() == url.ORDER_HISTORY_PAGE, "не перешли в историю заказов"

    @allure.title("Выход из профиля")
    def test_logout_account(self, driver, login_user):
        account_page = AccountPage(driver)
        account_page.open_page(url.BASE_URL)
        account_page.header.click_on_account_button()
        account_page.click_on_logout_button()
        assert account_page.check_url() == url.LOGIN_PAGE, "не вышли из профиля"
