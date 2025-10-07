from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class ResetPasswordPage(BasePage):
    url = '/reset-password'
    password_input = By.NAME, 'Введите новый пароль'
    show_password_btn = (
        By.XPATH,
        './/input[@name="Введите новый пароль"]/../div',
    )

    @step('Заполнить поле "Пароль"')
    def fill_password_field(self, password: str) -> None:
        self.set_text(self.password_input, password)

    @step('Кликнуть на кнопку переключения отображения пароля')
    def click_toggle_show_password_btn(self) -> None:
        self.click(self.show_password_btn)
