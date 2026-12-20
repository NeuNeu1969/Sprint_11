import json

import allure
import requests

from data import PHOTO_PATH
from urls import CREATE_LISTING_ENDPOINT, UPDATE_LISTING_ENDPOINT, LISTING_ENDPOINT, OWN_LISTINGS_ENDPOINT


def make_headers(token):
    return {"Authorization": "Bearer " + token}


@allure.step("Создать объявление")
def create_listing(token, listing):
    with open(PHOTO_PATH, "rb") as photo:
        return requests.post(CREATE_LISTING_ENDPOINT, headers=make_headers(token), data=listing,
                             files=[("images", ("photo.png", photo, "image/png"))])


@allure.step("Изменить объявление {listing_id}")
def update_listing(token, listing_id, listing):
    return requests.patch(UPDATE_LISTING_ENDPOINT + str(listing_id), headers=make_headers(token), data=listing)


@allure.step("Удалить объявление {listing_id}")
def delete_listing(token, listing_id):
    return requests.delete(LISTING_ENDPOINT + str(listing_id), headers=make_headers(token))


@allure.step("Получить объявления пользователя")
def get_own_listings(token):
    return requests.get(OWN_LISTINGS_ENDPOINT, headers=make_headers(token))
