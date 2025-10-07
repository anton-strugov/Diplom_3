from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import NoSuchElementException
from allure import step

from pages.base_page import BasePage


class OrderHistoryPage(BasePage):
    url = '/account/order-history'
    profile_lnk = By.XPATH, './/a[text()="Профиль"]'
    order_history_lnk = By.XPATH, './/a[text()="История заказов"]'
    order_card_template = By.XPATH, './/p[contains(text(), "{}")]/../..'
    logout_btn = By.XPATH, './/button[text()="Выйти"]'
    order_cards = By.XPATH, './/a[contains(@class, "OrderHistory")]'
    order_number = By.XPATH, './/p[contains(text(), "#")]'

    @step('Кликнуть по ссылке "Профиль"')
    def click_order_history_lnk(self) -> None:
        self.click(self.profile_lnk)

    @step('Кликнуть по кнопке "Выйти"')
    def click_login_btn(self) -> None:
        self.click(self.logout_btn)

    @step('Получить карточку заказа по номеру заказа')
    def get_order_card(self, order_id: int) -> WebElement | None:
        try:
            el = self.find_element(self.order_card_template, str(order_id))
        except NoSuchElementException:
            return None
        return el
