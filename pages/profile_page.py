from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class ProfilePage(BasePage):
    url = '/account/profile'
    email_field = By.NAME, 'name'
    profile_lnk = By.XPATH, './/a[text()="Профиль"]'
    order_history_lnk = By.XPATH, './/a[text()="История заказов"]'
    logout_btn = By.XPATH, './/button[text()="Выход"]'

    @step('Кликнуть по ссылке "История заказов"')
    def click_order_history_lnk(self) -> None:
        self.click(self.order_history_lnk)

    @step('Кликнуть по кнопке "Выход"')
    def click_login_btn(self) -> None:
        self.click(self.logout_btn)
