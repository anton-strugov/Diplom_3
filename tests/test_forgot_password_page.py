from typing import Tuple

from allure import title
from selenium.webdriver.remote.webdriver import WebDriver

from config import Config
from pages.header import Header
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage


class TestForgotPasswordPage:
    @title('Проверить форму восстановления пароля')
    def test_recover_password(
        self,
        driver: WebDriver,
        random_user_creds: Tuple[str, str, str],
    ) -> None:
        header = Header(driver)
        header.click_account_lnk()
        header.wait_until_element_visible(LoginPage.recover_password_lnk)
        LoginPage(driver).click_recover_password_lnk()
        page = ForgotPasswordPage(driver)
        assert page.is_element_visible(
            ForgotPasswordPage.forgot_password_caption,
        )
        assert page.is_url_equal(Config.BASE_URL + ForgotPasswordPage.url)
        page = ForgotPasswordPage(driver)
        page.fill_email_field(random_user_creds[0])
        page.click_recover_btn()
        assert page.is_element_visible(ResetPasswordPage.password_input)
        assert page.is_url_equal(Config.BASE_URL + ResetPasswordPage.url)
        page = ResetPasswordPage(driver)
        page.fill_password_field(random_user_creds[1])
        assert page.get_input_type(page.password_input) == 'password'
        page.click_toggle_show_password_btn()
        assert page.get_input_type(page.password_input) == 'text'
