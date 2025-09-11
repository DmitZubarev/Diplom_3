import pytest
import requests
from selenium import webdriver

from helpers import payload_generator
import resources.constants.pages_urls as url


@pytest.fixture(params=["Chrome"])
def driver(request):
    driver = None
    if request.param == "Chrome":
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=chrome_options)
    elif request.param == "Firefox":
        firefox_options = webdriver.FirefoxOptions()
        firefox_options.add_argument('--headless')
        firefox_options.add_argument("--width=1920")
        firefox_options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=firefox_options)
    else:
        ValueError("Невозможно создать экземпляр драйвера для этого браузера")

    yield driver

    driver.quit()

@pytest.fixture
def new_user():
    payload = payload_generator.user_create()
    resp = requests.post(url=url.API_REGISTER, data=payload).json()
    for key in ("accessToken", "refreshToken"):
        payload[key] = resp[key]

    yield payload

    requests.delete(url=url.API_USER, headers=payload_generator.user_auth(payload["accessToken"]))

@pytest.fixture
def login_user(driver, new_user):
    storage = {
        "accessToken": new_user["accessToken"],
        "refreshToken": new_user["refreshToken"],
    }

    driver.get(url.BASE_URL)
    for key, value in storage.items():
        driver.execute_script(
            "window.localStorage.setItem(arguments[0], arguments[1]);",
            key, value
        )
