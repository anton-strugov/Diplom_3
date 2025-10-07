from selenium.webdriver.common.by import By
from allure import step

from pages.base_page import BasePage


class LoginPage(BasePage):
    url = '/login'
    login_caption = By.XPATH, './/h2[text()="Вход"]'
    email_input = By.NAME, 'name'
    password_input = By.NAME, 'Пароль'
    recover_password_lnk = By.LINK_TEXT, 'Восстановить пароль'
    login_btn = By.XPATH, './/button[text()="Войти"]'

    @step('Проверить отображение страницы')
    def is_page_visible(self) -> bool:
        return self.is_element_visible(self.login_caption)

    @step('Заполнить форму авторизации')
    def fill_login_form(self, email: str, password: str) -> None:
        self.set_text(self.email_input, email)
        self.set_text(self.password_input, password)

    @step('Кликнуть по кнопке "Войти"')
    def click_login_btn(self) -> None:
        self.click(self.login_btn)

    @step('Кликнуть по ссылке "Восстановить пароль"')
    def click_recover_password_lnk(self) -> None:
        self.click(self.recover_password_lnk)
