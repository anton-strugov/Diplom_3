from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver

from config import Config
from pages.header import Header
from pages.order_history_page import OrderHistoryPage
from pages.profile_page import ProfilePage
from pages.login_page import LoginPage


class TestProfilePage:
    @title('Проверка перехода по клику на ссылку "История заказов"')
    def test_click_order_history(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
        new_order: int,
    ) -> None:
        Header(driver).click_account_lnk()
        page = ProfilePage(driver)
        page.wait_until_element_visible(page.order_history_lnk)
        page.click_order_history_lnk()
        assert page.is_element_visible(OrderHistoryPage.order_cards)
        assert page.is_url_equal(Config.BASE_URL + OrderHistoryPage.url)

    @title('Проверка выхода из аккаунта')
    def test_logout(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
    ) -> None:
        Header(driver).click_account_lnk()
        page = ProfilePage(driver)
        page.wait_until_element_visible(page.logout_btn)
        page.click_login_btn()
        assert page.is_element_visible(LoginPage.email_input)
        assert page.is_url_equal(Config.BASE_URL + LoginPage.url)
