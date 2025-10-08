from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    url = '/forgot-password'
    caption = By.XPATH, './/h2[text()="Восстановление пароля"]'
    email_input = By.NAME, 'name'
    recover_btn = By.XPATH, './/button[text()="Восстановить"]'

    @step('Проверить отображение страницы')
    def is_page_visible(self) -> bool:
        return self.is_element_visible(self.caption)

    @step('Заполнить форму авторизации')
    def fill_email_field(self, email: str) -> None:
        self.set_text(self.email_input, email)

    @step('Кликнуть по кнопке "Восстановить"')
    def click_recover_btn(self) -> None:
        self.click(self.recover_btn)
