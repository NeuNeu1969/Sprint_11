import allure

from data import USER_PASSWORD, EMAIL_ALREADY_USED_MESSAGE
from user_api import sign_up


@allure.feature("Регистрация пользователя")
class TestRegistration:

    @allure.title("Новый пользователь успешно регистрируется")
    def test_sign_up_new_email_returns_created(self, new_email):
        response = sign_up(new_email, USER_PASSWORD)

        assert response.status_code == 201
        assert response.json()["user"]["email"] == new_email
        assert response.json()["access_token"]["access_token"]

    @allure.title("Повторная регистрация с тем же email возвращает ошибку")
    def test_sign_up_existing_email_returns_error(self, user):
        response = sign_up(user["email"], USER_PASSWORD)

        assert response.status_code == 400
        assert response.json()["message"] == EMAIL_ALREADY_USED_MESSAGE
