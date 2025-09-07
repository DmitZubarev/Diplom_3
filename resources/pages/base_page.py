import allure
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.common import TimeoutException


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.browser_name = driver.capabilities['browserName']

    @allure.step('Открываем страницу {url}')
    def open_page(self, url):
        return self.driver.get(url)

    @allure.step('Получаем url текущей страницы')
    def check_url(self, timeout=1):
        current_url = self.driver.current_url
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.current_url != current_url
            )
            return self.driver.current_url
        except TimeoutException:
            return self.driver.current_url

    def wait_visibility(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(ec.visibility_of_element_located(locator))

    def wait_clickable(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(ec.element_to_be_clickable(locator))

    def click_on(self, locator, timeout=5):
        if self.browser_name == "Chrome":
            self.wait_clickable(locator, timeout).click()
        else:
            button = self.wait_clickable(locator, timeout)
            self.driver.execute_script("arguments[0].click();", button)

    def get_text(self, locator, timeout=5):
        return self.wait_visibility(locator, timeout).text

    def wait_no_text(self, locator, text, timeout=5):
        return WebDriverWait(self.driver, timeout).until_not(ec.text_to_be_present_in_element(locator, text))

    def get_attribute(self, locator, value, timeout=5):
        return self.wait_visibility(locator, timeout).get_attribute(value)

    def send_keys_to_input(self, locator, keys, timeout=5):
        self.wait_visibility(locator, timeout).send_keys(keys)

    def check_displaying(self, locator, timeout=5):
        return self.wait_visibility(locator, timeout).is_displayed()

    def waiting_disappearance_element(self, locator, timeout=1):
        WebDriverWait(self.driver, timeout).until(
            lambda d: not d.find_elements(*locator) or
                      all(not e.is_displayed() for e in d.find_elements(*locator))
        )

    def drag_and_drop_element(self, source_element, target_element):
        if self.browser_name == "Chrome":
            ActionChains(self.driver).drag_and_drop(source_element, target_element).perform()
        else:
            script = """
                function simulateHTML5DragAndDrop(sourceNode, destinationNode) {
                    var dataTransfer = new DataTransfer();
                    var dragStartEvent = new DragEvent('dragstart', {
                        bubbles: true,
                        cancelable: true,
                        dataTransfer: dataTransfer
                    });
                    sourceNode.dispatchEvent(dragStartEvent);

                    var dropEvent = new DragEvent('drop', {
                        bubbles: true,
                        cancelable: true,
                        dataTransfer: dataTransfer
                    });
                    destinationNode.dispatchEvent(dropEvent);
                    var dragEndEvent = new DragEvent('dragend', {
                        bubbles: true,
                        cancelable: true,
                        dataTransfer: dataTransfer
                    });
                    sourceNode.dispatchEvent(dragEndEvent);
                }
                simulateHTML5DragAndDrop(arguments[0], arguments[1]);
            """
            self.driver.execute_script(script, source_element, target_element)


class Header(BasePage):
    _LINK_BUTTON_CONSTRUCTOR = (By.XPATH, ".//a[p[normalize-space()='Конструктор']]")
    _LINK_BUTTON_ORDER_FEED = (By.XPATH, ".//a[p[normalize-space()='Лента Заказов']]")
    _LINK_BUTTON_ACCOUNT = (By.XPATH, ".//a[p[normalize-space()='Личный Кабинет']]")
    _OVERLAY = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")

    @allure.step("Ждем исчезновения оверлея")
    def waiting_overlay(self, timeout=1):
        self.waiting_disappearance_element(self._OVERLAY, timeout)

    @allure.step("Кликаем по кнопке 'Личный кабинет'")
    def click_on_account_button(self):
        self.click_on(self._LINK_BUTTON_ACCOUNT)

    @allure.step("Кликаем по кнопке 'Лента заказов'")
    def click_on_feed_button(self):
        self.click_on(self._LINK_BUTTON_ORDER_FEED)

    @allure.step("Кликаем по кнопке 'Конструктор'")
    def click_on_constructor_button(self):
        self.click_on(self._LINK_BUTTON_CONSTRUCTOR)
