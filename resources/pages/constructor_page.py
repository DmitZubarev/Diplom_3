import allure

from resources.pages.base_page import BasePage, Header
from resources.locators.constructor_locators import ConstructorLocators


class ConstructorPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)

    @allure.step("Кликаем на ингредиент")
    def click_on_ingredient(self):
        self.click_on(ConstructorLocators.INGREDIENT)

    @allure.step("Кликаем по кнопке закрытия модального окна ингредиента")
    def click_on_ingredient_popup_close_button(self):
        self.click_on(ConstructorLocators.INGREDIENT_POP_UP_CLOSE_BUTTON)

    @allure.step("Получаем счетчик ингредиента")
    def get_ingredient_counter(self):
        return self.get_text(ConstructorLocators.INGREDIENT_COUNTER)

    @allure.step("Добавляем ингредиент в корзину")
    def add_ingredient_to_basket(self):
        ingredient = self.driver.find_element(*ConstructorLocators.INGREDIENT)
        basket = self.driver.find_element(*ConstructorLocators.ORDER_BASKET)
        self.drag_and_drop_element(ingredient, basket)

    @allure.step("Кликаем по кнопке оформления заказа")
    def click_on_order_place_button(self):
        self.click_on(ConstructorLocators.ORDER_PLACE_BUTTON)

    @allure.step("Ждем отображения номера заказа")
    def wait_order_number(self):
        """ без ожидания стабильно падаем в FF"""
        self.wait_visibility(ConstructorLocators.ORDER_NUMBER)
        self.wait_no_text(ConstructorLocators.ORDER_NUMBER, "9999")

    @allure.step("Получаем номер заказа")
    def get_order_number(self):
        return self.get_text(ConstructorLocators.ORDER_NUMBER)

    @allure.step("Кликаем по кнопке закрытия модального окна заказа")
    def click_on_order_popup_close_button(self):
        self.click_on(ConstructorLocators.ORDER_POP_UP_CLOSE_BUTTON)

    @allure.step("Оформляем заказ")
    def place_order(self):
        self.header.waiting_overlay()
        self.add_ingredient_to_basket()
        self.click_on_order_place_button()
        self.wait_order_number()
        order_number = self.get_order_number()
        self.click_on_order_popup_close_button()
        return order_number
