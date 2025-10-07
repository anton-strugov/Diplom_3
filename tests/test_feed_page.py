from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver

from pages.header import Header
from pages.feed_page import FeedPage
from pages.profile_page import ProfilePage
from pages.order_history_page import OrderHistoryPage
from pages.constructor_page import ConstructorPage


class TestFeedPage:
    @title('Проверка открытия деталей заказа')
    def test_order_card_click_show_details(
        self,
        driver: WebDriver,
    ) -> None:
        Header(driver).click_feed_lnk()
        page = FeedPage(driver)
        page.wait_until_element_visible(page.caption)
        page.click_order_card()
        assert page.is_element_visible(page.order_details_modal)

    @title('Проверка наличия в ленте заказа из истории заказов пользователя')
    def test_new_order_in_user_history_and_feed(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
        new_order: int,
    ) -> None:
        Header(driver).click_feed_lnk()
        page = FeedPage(driver)
        page.wait_until_element_visible(page.caption)
        assert page.get_order_card(new_order) is not None
        Header(driver).click_account_lnk()
        ProfilePage(driver).click_order_history_lnk()
        page = OrderHistoryPage(driver)
        page.wait_until_element_visible(page.order_cards)
        assert page.get_order_card(new_order) is not None

    @title('Проверка увеличения счетчиков при создании нового заказа')
    def test_counters_increased_after_order_creation(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
    ) -> None:
        header = Header(driver)
        header.click_feed_lnk()
        page = FeedPage(driver)
        page.wait_until_element_visible(page.total_orders)
        total_orders = page.get_total_orders_value()
        total_orders_today = page.get_total_orders_today_value()
        header.click_constructor_lnk()
        ConstructorPage(driver).create_order(1)
        header.click_feed_lnk()
        page.wait_until_element_visible(page.total_orders)
        assert total_orders + 1 == page.get_total_orders_value()
        assert total_orders_today + 1 == page.get_total_orders_today_value()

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
