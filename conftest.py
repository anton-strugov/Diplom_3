import random
import string
from typing import Tuple, Generator

from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
import pytest

from config import Config
from http_client import Client
from stellar_burgers_api import StellarBurgersAPI
from pages.login_page import LoginPage
from pages.constructor_page import ConstructorPage


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request) -> Generator[WebDriver, None, None]:
    browser_name = request.param
    if browser_name == 'chrome':
        driver = webdriver.Chrome()
    elif browser_name == 'firefox':
        driver = webdriver.Firefox()
    else:
        raise Exception(f'Неизвестный браузер {browser_name}')
    driver.maximize_window()
    driver.get(Config.BASE_URL)
    yield driver
    driver.quit()


@pytest.fixture
def client() -> Client:
    return Client(Config.BASE_URL)


@pytest.fixture
def random_user_creds(
    client: Client,
) -> Generator[Tuple[str, str, str], None, None]:
    def generate_random_string(length: int):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    email = f'{generate_random_string(10)}@{generate_random_string(5)}.ru'
    password = generate_random_string(10)
    name = generate_random_string(10)
    yield email, password, name
    api = StellarBurgersAPI(client)
    _, json = api.login_user(email, password)
    token = json.get('accessToken')
    if token is not None:
        _, json = api.delete_user()
        if json.get('success') is not True:
            raise Exception('Ошибка удаления пользователя в фиксутре', json)


@pytest.fixture
def registered_new_user(
    client: Client,
    random_user_creds: Tuple[str, str, str],
) -> Tuple[str, str, str]:
    api = StellarBurgersAPI(client)
    status_code, json = api.create_user(*random_user_creds)
    if status_code != 200 or json.get('success') is not True:
        raise Exception('Ошибка при создании пользователя в фикстуре')
    return random_user_creds


@pytest.fixture
def user_login(
    driver: WebDriver,
    registered_new_user: Tuple[str, str, str],
) -> Tuple[str, str, str]:
    page = LoginPage(driver)
    driver.get(Config.BASE_URL + page.url)
    page.wait_until_element_visible(page.login_btn)
    page.fill_login_form(registered_new_user[0], registered_new_user[1])
    page.click_login_btn()
    return registered_new_user


@pytest.fixture
def new_order(driver: WebDriver) -> int:
    return ConstructorPage(driver).create_order()
