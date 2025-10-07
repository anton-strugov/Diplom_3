from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class ProfilePage(BasePage):
    url = '/account/profile'
    email_field = By.NAME, 'name'
    order_history_lnk = By.XPATH, './/a[text()="История заказов"]'
    logout_btn = By.XPATH, './/button[text()="Выход"]'

    @step('Проверить отображение страницы')
    def is_page_visible(self) -> bool:
        return self.is_element_visible(self.email_field)

    @step('Кликнуть по ссылке "История заказов"')
    def click_order_history_lnk(self) -> None:
        self.click(self.order_history_lnk)

    @step('Кликнуть по кнопке "Выход"')
    def click_logout_btn(self) -> None:
        self.click(self.logout_btn)
