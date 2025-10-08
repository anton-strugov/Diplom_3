import random

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from allure import step

from pages.base_page import BasePage


class ConstructorPage(BasePage):
    url = '/'
    caption = By.XPATH, './/h1[text()="Соберите бургер"]'
    ingredient_card_lnk = (
        By.XPATH,
        './/a[contains(@class, "BurgerIngredient")]',
    )
    ingredient_card_lnk_template = (By.XPATH, './/p[text()="{}"]/parent::a')
    ingredient_card_modal_caption = (
        By.XPATH,
        './/h2[text()="Детали ингредиента"]',
    )
    ingredient_card_modal_close_btn = (
        By.XPATH,
        './/h2[text()="Детали ингредиента"]/../../button',
    )
    ingredient_card_counter = By.XPATH, './/p[contains(@class, "counter")]'
    basket = By.XPATH, './/section[contains(@class, "basket")]'
    order_btn = By.XPATH, './/button[text()="Оформить заказ"]'
    order_modal_caption = (By.XPATH, './/p[text()="идентификатор заказа"]')
    order_modal_order_id = (
        By.XPATH,
        './/p[text()="идентификатор заказа"]/../h2',
    )
    order_modal_close_btn = (
        By.XPATH,
        './/p[text()="идентификатор заказа"]/../../button',
    )
    loader = By.XPATH, './/img[contains(@class, "loading")]'

    @step('Проверить отображение страницы')
    def is_page_visible(self) -> bool:
        return self.is_element_visible(self.caption)

    @step('Кликнуть по карточке ингредиента')
    def click_ingredient_card(self, index: int | None = None) -> None:
        cards = self.find_elements(self.ingredient_card_lnk)
        if index is None:
            index = random.randint(0, len(cards) - 1)
        card = cards[index]
        self.scroll_to_element(card)
        card.click()

    @step('Проверить отображение модального окна деталей ингредиента')
    def is_ingredient_details_modal_visible(self) -> bool:
        return self.is_element_visible(self.ingredient_card_modal_caption)

    @step('Проверить отсутствие модального окна деталей ингредиента')
    def is_ingredient_details_modal_invisible(self) -> bool:
        return self.is_element_invisible(self.ingredient_card_modal_caption)

    @step('Кликнуть по кнопке закрытия деталей ингредиента')
    def click_ingredient_details_close_btn(self) -> None:
        self.click(self.ingredient_card_modal_close_btn)

    @step('Добавить ингредиент в корзину')
    def add_ingredient_to_cart(self, name_or_index: str | int = 0) -> None:
        if type(name_or_index) is str:
            card = self.get_card_by_name(name_or_index)
        elif type(name_or_index) is int:
            card = self.find_elements(self.ingredient_card_lnk)[name_or_index]
        else:
            return
        self.scroll_to_element(card)
        self.drag_and_drop(card, self.basket)

    @step('Получить карточку ингредиента по названию')
    def get_card_by_name(self, name: str) -> WebElement:
        return self.find_element(self.ingredient_card_lnk_template, name)

    @step('Получить значение счетчика на карточке ингредиента')
    def get_card_counter_value(self, name: str) -> int:
        card = self.get_card_by_name(name)
        counter_value = card.find_element(
            *self.ingredient_card_counter,
        ).text
        return int(counter_value)

    @step('Кликнуть по кнопке "Оформить заказ"')
    def click_order_btn(self) -> None:
        self.find_element(self.order_btn).click()

    @step('Кликнуть по кнопке закрытия информации о создании заказа')
    def click_order_modal_close_btn(self) -> None:
        self.click(self.order_modal_close_btn)

    @step('Создать заказ')
    def create_order(self, ingredients_count: int = 6) -> int:
        self.wait_until_element_visible(self.basket)
        for i in range(ingredients_count):
            self.add_ingredient_to_cart(i)
        self.click_order_btn()
        self.is_element_invisible(self.loader)
        order_id = int(self.find_element(self.order_modal_order_id).text)
        self.click_order_modal_close_btn()
        return order_id
