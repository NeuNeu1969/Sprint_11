import allure
import pytest

from data import CATEGORIES, LISTING
from listing_api import create_listing, delete_listing


@allure.feature("Создание объявления")
class TestCreateListing:

    @allure.title("Объявление создаётся в категории {category}")
    @pytest.mark.parametrize("category", CATEGORIES)
    def test_create_listing_in_category_returns_created(self, user, category):
        data = dict(LISTING, category=category)
        response = create_listing(user["token"], data)
        delete_listing(user["token"], response.json()["id"])

        assert response.status_code == 201
        assert response.json()["category"] == category
        assert response.json()["name"] == LISTING["name"]
