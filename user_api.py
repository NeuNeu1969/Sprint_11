import allure
import requests

from urls import SIGNUP_ENDPOINT, SIGNIN_ENDPOINT


@allure.step("Зарегистрировать пользователя {email}")
def sign_up(email, password):
    return requests.post(SIGNUP_ENDPOINT, json={"email": email, "password": password})


@allure.step("Авторизовать пользователя {email}")
def sign_in(email, password):
    return requests.post(SIGNIN_ENDPOINT, json={"email": email, "password": password})
