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

    @step('Проверить отображение страницы')
    def is_page_visible(self) -> bool:
        return self.is_element_visible(self.password_input)

    @step('Заполнить поле "Пароль"')
    def fill_password_field(self, password: str) -> None:
        self.wait_until_element_visible(self.password_input)
        self.set_text(self.password_input, password)

    @step('Кликнуть на кнопку переключения отображения пароля')
    def click_toggle_show_password_btn(self) -> None:
        self.click(self.show_password_btn)

    @step('Получить тип поля вводе пароля')
    def get_password_field_type(self) -> str | None:
        return self.get_input_type(self.password_input)
