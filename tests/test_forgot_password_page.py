from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver

from config import Config
from pages.header import Header
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage


class TestForgotPasswordPage:
    @title('Проверка перехода по ссылке "Восстановить пароль"')
    def test_recover_password(self, driver: WebDriver) -> None:
        Header(driver).click_account_lnk()
        LoginPage(driver).click_recover_password_lnk()
        page = ForgotPasswordPage(driver)
        assert page.is_page_visible()
        assert page.is_url_equal(Config.BASE_URL + ForgotPasswordPage.url)

    @title('Проверка заполнения и отправки формы восстановления пароля')
    def test_fill_and_submit_recover_password_form(
        self,
        driver: WebDriver,
        random_user_creds: Tuple[str, str, str],
    ) -> None:
        Header(driver).click_account_lnk()
        LoginPage(driver).click_recover_password_lnk()
        page = ForgotPasswordPage(driver)
        page.fill_email_field(random_user_creds[0])
        page.click_recover_btn()
        assert ResetPasswordPage(driver).is_page_visible()
        assert page.is_url_equal(Config.BASE_URL + ResetPasswordPage.url)

    @title('Проверка кнопки отображения вводимого пароля')
    def test_show_password_btn(
        self,
        driver: WebDriver,
        random_user_creds: Tuple[str, str, str],
    ) -> None:
        Header(driver).click_account_lnk()
        LoginPage(driver).click_recover_password_lnk()
        forg_pass = ForgotPasswordPage(driver)
        forg_pass.fill_email_field(random_user_creds[0])
        forg_pass.click_recover_btn()
        reset_pass = ResetPasswordPage(driver)
        reset_pass.fill_password_field(random_user_creds[1])
        assert reset_pass.get_password_field_type() == 'password'
        reset_pass.click_toggle_show_password_btn()
        assert reset_pass.get_password_field_type() == 'text'
