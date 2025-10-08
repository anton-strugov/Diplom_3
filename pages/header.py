from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class Header(BasePage):
    constructor_lnk = By.XPATH, './/p[text()="Конструктор"]/parent::a'
    feed_lnk = By.XPATH, './/p[text()="Лента Заказов"]/parent::a'
    account_lnk = By.XPATH, './/p[text()="Личный Кабинет"]/parent::a'

    @step('Кликнуть по ссылке "Конструктор"')
    def click_constructor_lnk(self) -> None:
        self.click(self.constructor_lnk)

    @step('Кликнуть по ссылке "Лента Заказов"')
    def click_feed_lnk(self) -> None:
        self.click(self.feed_lnk)

    @step('Кликнуть по ссылке "Личный Кабинет"')
    def click_account_lnk(self) -> None:
        self.click(self.account_lnk)
