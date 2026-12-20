import pytest

from data import USER_PASSWORD, LISTING
from generators import generate_email
from listing_api import create_listing, delete_listing
from user_api import sign_up


@pytest.fixture
def new_email():
    return generate_email()


@pytest.fixture
def user(new_email):
    # Пользователь, созданный через API; удалить его стенд не даёт
    response = sign_up(new_email, USER_PASSWORD)
    return {"email": new_email, "token": response.json()["access_token"]["access_token"]}


@pytest.fixture
def other_user():
    email = generate_email()
    response = sign_up(email, USER_PASSWORD)
    return {"email": email, "token": response.json()["access_token"]["access_token"]}


@pytest.fixture
def listing(user):
    response = create_listing(user["token"], LISTING)
    yield response.json()
    delete_listing(user["token"], response.json()["id"])
