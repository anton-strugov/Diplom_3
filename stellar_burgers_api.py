from typing import Tuple, Dict, Any, List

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

    @allure.step('Выход из системы пользователя')
    def logout_user(
        self,
        refresh_token: str | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {'token': refresh_token}
        status_code, json = self.client.send_request(
            '/api/auth/logout',
            'POST',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Обновить токен')
    def refresh_token(
        self,
        refresh_token: str | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {'token': refresh_token}
        status_code, json = self.client.send_request(
            '/api/auth/token',
            'POST',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Получить данные пользователя')
    def get_user(self) -> Tuple[int, Dict[Any, Any]]:
        status_code, json = self.client.send_request(
            '/api/auth/user',
            'GET',
        )
        return status_code, json

    @allure.step('Обновить данные пользователя')
    def patch_user(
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
            '/api/auth/user',
            'PATCH',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Получить список заказов пользователя')
    def get_user_orders(self) -> Tuple[int, Dict[Any, Any]]:
        status_code, json = self.client.send_request(
            '/api/orders',
            'GET',
        )
        return status_code, json

    @allure.step('Получить список всех заказов')
    def get_all_orders(self) -> Tuple[int, Dict[Any, Any]]:
        status_code, json = self.client.send_request(
            '/api/orders/all',
            'GET',
        )
        return status_code, json

    @allure.step('Создать заказ')
    def create_order(
        self,
        ingredients: List[str],
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {
            'ingredients': ingredients,
        }
        status_code, json = self.client.send_request(
            '/api/orders',
            'POST',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Получить список доступных ингредиентов')
    def get_ingredients_list(self) -> Tuple[int, Dict[Any, Any]]:
        status_code, json = self.client.send_request(
            '/api/ingredients',
            'GET',
        )
        return status_code, json
