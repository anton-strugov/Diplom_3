from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver
import pytest

from pages.constructor_page import ConstructorPage
from test_data.constructor import TEST_COUNTER_DATA


class TestConstructorPage:
    @title('Проверка открытия деталей ингредиента')
    def test_ingredient_card_click_show_details(
        self,
        driver: WebDriver,
    ) -> None:
        page = ConstructorPage(driver)
        page.click_ingredient_card()
        assert page.is_ingredient_details_modal_visible()

    @title('Проверка закрытия деталей ингредиента')
    def test_close_ingredient_details(
        self,
        driver: WebDriver,
    ) -> None:
        page = ConstructorPage(driver)
        page.click_ingredient_card()
        page.click_ingredient_details_close_btn()
        assert page.is_ingredient_details_modal_invisible()

    @pytest.mark.parametrize('name, count, total', TEST_COUNTER_DATA)
    @title('Проверить изменение счетчика при добавлении ингредиента в корзину')
    def test_ingredient_counter(
        self,
        driver: WebDriver,
        name: str,
        count: int,
        total: int,
    ) -> None:
        page = ConstructorPage(driver)
        for _ in range(count):
            page.add_ingredient_to_cart(name)
        assert page.get_card_counter_value(name) == total

    @title('Проверка создания заказа авторизованным пользователем')
    def test_create_order_logged_in_user(
        self,
        driver: WebDriver,
        user_login: Tuple[str, str, str],
    ) -> None:
        page = ConstructorPage(driver)
        assert page.create_order() is not None
