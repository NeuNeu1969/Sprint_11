import pytest

from data import USER_PASSWORD
from generators import generate_email
from user_api import sign_up


@pytest.fixture
def new_email():
    return generate_email()


@pytest.fixture
def user(new_email):
    # Пользователь, созданный через API; удалить его стенд не даёт
    response = sign_up(new_email, USER_PASSWORD)
    return {"email": new_email, "token": response.json()["access_token"]["access_token"]}
