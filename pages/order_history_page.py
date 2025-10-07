from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class OrderHistoryPage(BasePage):
    url = '/account/order-history'
    order_card_template = By.XPATH, './/p[contains(text(), "{}")]/../..'
    order_cards = By.XPATH, './/a[contains(@class, "OrderHistory")]'
    # order_number = By.XPATH, './/p[contains(text(), "#")]'

    @step('Проверить отображение страницы')
    def is_page_visible(self) -> bool:
        return self.is_element_visible(self.order_cards)

    @step('Проверить отображение карточки заказа')
    def is_order_card_visible(self, order_id: int) -> bool:
        return self.is_element_invisible((
            self.order_card_template[0],
            self.order_card_template[1].format(order_id),
        ))
