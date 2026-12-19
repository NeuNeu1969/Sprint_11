import allure

from data import USER_PASSWORD
from user_api import sign_in


@allure.feature("Авторизация пользователя")
class TestLogin:

    @allure.title("Зарегистрированный пользователь успешно авторизуется")
    def test_sign_in_registered_user_returns_token(self, user):
        response = sign_in(user["email"], USER_PASSWORD)

        assert response.status_code == 201
        assert response.json()["user"]["email"] == user["email"]
        assert response.json()["token"]["access_token"]
