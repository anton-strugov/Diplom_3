from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver

from pages.header import Header
from pages.feed_page import FeedPage
from pages.constructor_page import ConstructorPage


class TestFeedPage:
    @title('Проверка открытия деталей заказа')
    def test_order_card_click_show_details(
        self,
        driver: WebDriver,
    ) -> None:
        Header(driver).click_feed_lnk()
        page = FeedPage(driver)
        page.click_order_card()
        assert page.is_order_details_modal_visible()

    @title('Проверка наличия нового заказа пользователя в ленте заказа')
    def test_new_order_in_feed(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
        new_order: int,
    ) -> None:
        Header(driver).click_feed_lnk()
        feed = FeedPage(driver)
        assert feed.is_order_card_visible(new_order)

    @title('Проверка увеличения счетчиков при создании нового заказа')
    def test_counters_increased_after_order_creation(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
    ) -> None:
        header = Header(driver)
        header.click_feed_lnk()
        feed = FeedPage(driver)
        total_orders = feed.get_total_orders_value()
        total_orders_today = feed.get_total_orders_today_value()
        header.click_constructor_lnk()
        ConstructorPage(driver).create_order(1)
        header.click_feed_lnk()
        assert total_orders + 1 == feed.get_total_orders_value()
        assert total_orders_today + 1 == feed.get_total_orders_today_value()

    @title('Проверка наличия номера созданного заказа в списке "В работе"')
    def test_new_order_id_in_progress_list(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
        new_order: int,
    ) -> None:
        header = Header(driver)
        header.click_feed_lnk()
        page = FeedPage(driver)
        assert page.is_new_order_id_in_progress_list(new_order)
