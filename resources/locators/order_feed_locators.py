from selenium.webdriver.common.by import By


class OrderFeedLocators:

    ORDER = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__OLh59')]/li[1]/a")
    ORDER_DETAIL_POP_UP = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5')]//p[text()='Cостав']")

    ORDER_IN_WORK = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul[1]/li[1]")
    ORDERS_ALL_TIME = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    ORDERS_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    @staticmethod
    def get_order_id(order_id):
        return By.XPATH, f"//p[text()='{order_id}']"
