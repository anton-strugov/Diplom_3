from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver

from config import Config
from pages.header import Header
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from pages.profile_page import ProfilePage


class TestHeader:
    @title('Проверка перехода по клику на ссылку "Конструктор"')
    def test_click_constructor(self, driver: WebDriver) -> None:
        header = Header(driver)
        header.click_feed_lnk()
        header.wait_until_element_visible(FeedPage.caption)
        header.click_constructor_lnk()
        assert header.is_element_visible(ConstructorPage.caption)
        assert header.is_url_equal(Config.BASE_URL + ConstructorPage.url)

    @title('Проверка перехода по клику на ссылку "Лента заказов"')
    def test_click_feed(self, driver: WebDriver) -> None:
        header = Header(driver)
        header.click_feed_lnk()
        assert header.is_element_visible(FeedPage.caption)
        assert header.is_url_equal(Config.BASE_URL + FeedPage.url)

    @title(
        'Проверка перехода по клику на ссылку "Личный кабинет". '
        'Пользователь авторизован'
    )
    def test_click_account(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
    ) -> None:
        header = Header(driver)
        header.click_account_lnk()
        assert header.is_element_visible(ProfilePage.email_field)
        assert header.is_url_equal(Config.BASE_URL + ProfilePage.url)
