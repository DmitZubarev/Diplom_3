from selenium.webdriver.common.by import By


class ConstructorLocators:

    INGREDIENT = (By.XPATH, "//h2[text()='Булки']/following-sibling::ul[1]/a[1]")
    INGREDIENT_COUNTER = (By.XPATH, "//h2[text()='Булки']/following::a[1]//p[contains(@class,'counter_counter__num')]")

    INGREDIENT_POP_UP = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5')]//h2[text()='Детали ингредиента']")
    INGREDIENT_POP_UP_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")

    ORDER_BASKET = (By.XPATH, "//span[contains(@class, 'BurgerConstructor_basket__listContainer')]")
    ORDER_PLACE_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    ORDER_CONFIRM_POP_UP = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5')]//p[text()='идентификатор заказа']")
    ORDER_POP_UP_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'modal__close')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m') and contains(@class, 'text_type_digits-large')]")
