from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver

from pages.header import Header
from pages.profile_page import ProfilePage
from pages.order_history_page import OrderHistoryPage


class TestOrderHistoryPage:
    @title('Проверка наличия в истории заказов нового заказа')
    def test_new_order_in_user_history(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
        new_order: int,
    ) -> None:
        Header(driver).click_account_lnk()
        ProfilePage(driver).click_order_history_lnk()
        history = OrderHistoryPage(driver)
        assert history.is_order_card_visible(new_order)
