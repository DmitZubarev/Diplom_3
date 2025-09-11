from selenium.webdriver.common.by import By


class AccountLocators:

    FIELD_EMAIL = (By.XPATH, "//fieldset[.//label[normalize-space()='Email']]//input")
    FIELD_PASSWORD = (By.XPATH, "//fieldset[.//label[normalize-space()='Пароль']]//input")
    FIELD_RECOVER_PASSWORD = (By.XPATH, "//label[normalize-space()='Пароль']/parent::div")

    BUTTON_RECOVER = (By.XPATH, "//button[normalize-space()='Восстановить']")
    BUTTON_EYE_PASSWORD = (By.XPATH, "//fieldset[.//label[normalize-space()='Пароль']]//div[contains(@class,'input__icon-action')]")

    LINK_RECOVER_PASSWORD = (By.XPATH, "//a[normalize-space()='Восстановить пароль']")

    ACCOUNT_BUTTON_ORDER_HISTORY = (By.XPATH, "//nav//a[normalize-space()='История заказов']")
    ACCOUNT_BUTTON_LOGOUT = (By.XPATH, "//nav//button[normalize-space()='Выход']")

    ORDER_USER = (By.XPATH, "(//ul[contains(@class, 'OrderHistory_list__KcLDB')]/li[1]//p[contains(@class,'text_type_digits-default')])[1]")
