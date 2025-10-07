import random

from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class FeedPage(BasePage):
    url = '/feed'
    caption = By.XPATH, './/h1[text()="Лента заказов"]'
    order_cards = By.XPATH, './/a[contains(@class, "OrderHistory")]'
    order_card_template = By.XPATH, './/p[contains(text(), "{}")]/../..'
    order_details_composition = (
        By.XPATH,
        './/div[contains(@class, "Modal_orderBox")]//p[text()="Cостав"]',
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

    @step('Проверить отображение страницы')
    def is_page_visible(self) -> bool:
        return self.is_element_visible(self.caption)

    @step('Кликнуть по карточке заказа')
    def click_order_card(self, index: int | None = None) -> None:
        self.wait_until_element_visible(self.order_cards)
        cards = self.find_elements(self.order_cards)
        if index is None:
            index = random.randint(0, len(cards) - 1)
        card = cards[index]
        self.scroll_to_element(card)
        card.click()

    @step('Проверить отображение карточки заказа')
    def is_order_card_visible(self, order_id: int) -> bool:
        return self.is_element_invisible((
            self.order_card_template[0],
            self.order_card_template[1].format(order_id),
        ))

    @step('Получить значение счетчика "Выполнено за все время"')
    def get_total_orders_value(self) -> int:
        self.wait_until_element_visible(self.total_orders)
        return int(self.find_element(self.total_orders).text)

    @step('Получить значение счетчика "Выполнено за сегодня"')
    def get_total_orders_today_value(self) -> int:
        self.wait_until_element_visible(self.total_orders_today)
        return int(self.find_element(self.total_orders_today).text)

    @step('Ожидать появления заказа в списке "В работе"')
    def is_new_order_id_in_progress_list(self, order_id: int) -> bool:
        return self.is_element_visible((
            self.order_in_progress_template[0],
            self.order_in_progress_template[1].format(order_id),
        ))

    @step('Проверить отображение модального окна деталей заказа')
    def is_order_details_modal_visible(self) -> bool:
        return self.is_element_visible(self.order_details_composition)
