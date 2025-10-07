from typing import Tuple, Dict, Any

import allure

from http_client import Client
from utils import del_keys_with_none_value


class StellarBurgersAPI:
    def __init__(self, client: Client) -> None:
        self.client = client

    @allure.step('Создать пользователя')
    def create_user(
        self,
        email: str | None,
        password: str | None,
        name: str | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {
            'email': email,
            'password': password,
            'name': name,
        }
        status_code, json = self.client.send_request(
            '/api/auth/register',
            'POST',
            del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Удалить пользователя')
    def delete_user(self) -> Tuple[int, Dict[Any, Any]]:
        status_code, json = self.client.send_request(
            '/api/auth/user',
            'DELETE',
        )
        return status_code, json

    @allure.step('Авторизация пользователя')
    def login_user(
        self,
        email: str | None,
        password: str | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {'email': email, 'password': password}
        status_code, json = self.client.send_request(
            '/api/auth/login',
            'POST',
            json=del_keys_with_none_value(payload),
        )
        token = json.get('accessToken')
        if token is not None:
            self.client.session.headers.update({'Authorization': token})
        return status_code, json
