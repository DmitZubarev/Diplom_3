import allure

from resources.pages.recover_password_page import RecoverPasswordPage
import resources.constants.pages_urls as url
from resources.locators.account_locators import AccountLocators as locator
from helpers.data_generator import generate_credentials as gen_creds


@allure.suite("Проверки формы восстановления пароля")
class TestResetPassword:

    @allure.title("Переход на страницу восстановления пароля")
    def test_follow_recover_password(self, driver):
        recover_page = RecoverPasswordPage(driver)
        recover_page.open_page(url.LOGIN_PAGE)
        recover_page.click_on_link_recover_button()
        assert recover_page.check_url() == url.FORGOT_PASSWORD_PAGE, "не перешли на страницу восстановления пароля"

    @allure.title("Ввод почты в форме восстановления пароля")
    def test_email_check(self, driver, new_user):
        recover_page = RecoverPasswordPage(driver)
        recover_page.open_page(url.FORGOT_PASSWORD_PAGE)
        recover_page.set_email(new_user["email"])
        assert recover_page.get_attribute(locator.FIELD_EMAIL, "value") == new_user["email"], \
            "не удалось ввести почту"

    @allure.title("Переход к следующему шагу по кнопке 'Восстановить'")
    def test_recover_button(self, driver):
        recover_page = RecoverPasswordPage(driver)
        recover_page.open_page(url.FORGOT_PASSWORD_PAGE)
        recover_page.set_email(gen_creds()[0])
        recover_page.click_on_recover_button()
        assert recover_page.check_url() == url.RECOVER_PASSWORD_PAGE, "не перешли к следующему шагу"

    @allure.title("Изменение видимости пароля в форме восстановления пароля")
    def test_eye_button(self, driver):
        recover_page = RecoverPasswordPage(driver)
        recover_page.open_page(url.FORGOT_PASSWORD_PAGE)
        recover_page.set_email(gen_creds()[0])
        recover_page.click_on_recover_button()
        recover_page.set_password(gen_creds()[1])
        recover_page.click_on_show_pass_button()
        assert "input_status_active" in recover_page.get_attribute(locator.FIELD_RECOVER_PASSWORD, "class"), \
            "поле 'Пароль' не активно"
