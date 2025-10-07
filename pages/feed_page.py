import random

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.remote.webelement import WebElement
from allure import step

from pages.base_page import BasePage


class FeedPage(BasePage):
    url = '/feed'
    caption = By.XPATH, './/h1[text()="Лента заказов"]'
    order_cards = By.XPATH, './/a[contains(@class, "OrderHistory")]'
    order_card_template = By.XPATH, './/p[contains(text(), "{}")]/../..'
    order_details_modal = (
        By.XPATH,
        './/div[contains(@class, "Modal_orderBox")]',
    )
    order_details_modal_close_btn = (
        By.XPATH,
        './/div[contains(@class, "Modal_orderBox")]/../button',
    )
    order_in_progress_template = (
        By.XPATH,
        './/ul[contains(@class, "orderListReady")]/li[contains(., "{}")]',
    )
    total_orders = (
        By.XPATH,
        (
            './/p[text()="Выполнено за все время:"]/../'
            'p[contains(@class, "OrderFeed_number")]'
        ),
    )
    total_orders_today = (
        By.XPATH,
        (
            './/p[text()="Выполнено за сегодня:"]/../'
            'p[contains(@class, "OrderFeed_number")]'
        ),
    )

    @step('Кликнуть по карточке заказа')
    def click_order_card(self, index: int | None = None) -> None:
        cards = self.find_elements(self.order_cards)
        if index is None:
            index = random.randint(0, len(cards) - 1)
        card = cards[index]
        self.scroll_to_element(card)
        card.click()

    @step('Получить карточку заказа по номеру заказа')
    def get_order_card(self, order_id: int) -> WebElement | None:
        try:
            el = self.find_element(self.order_card_template, str(order_id))
        except NoSuchElementException:
            return None
        return el

    @step('Получить значение счетчика "Выполнено за все время"')
    def get_total_orders_value(self) -> int:
        return int(self.find_element(self.total_orders).text)

    @step('Получить значение счетчика "Выполнено за сегодня"')
    def get_total_orders_today_value(self) -> int:
        return int(self.find_element(self.total_orders_today).text)

    @step('Ожидать появления заказа в списке "В работе"')
    def is_new_order_id_in_progress_list(self, order_id: int) -> bool:
        return self.is_element_visible((
            self.order_in_progress_template[0],
            self.order_in_progress_template[1].format(order_id),
        ))
