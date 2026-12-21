import allure

from data import LISTING, NEW_LISTING_PRICE, EDIT_FORBIDDEN_MESSAGE
from listing_api import update_listing


@allure.feature("Редактирование объявления")
class TestEditListing:

    @allure.title("Владелец успешно меняет цену объявления")
    def test_update_listing_price_by_owner_returns_ok(self, user, listing):
        data = dict(LISTING, price=NEW_LISTING_PRICE)
        response = update_listing(user["token"], listing["id"], data)

        assert response.status_code == 200
        assert response.json()["price"] == int(NEW_LISTING_PRICE)

    @allure.title("Чужое объявление изменить нельзя")
    def test_update_listing_by_other_user_returns_error(self, other_user, listing):
        data = dict(LISTING, price=NEW_LISTING_PRICE)
        response = update_listing(other_user["token"], listing["id"], data)

        assert response.status_code == 401
        assert response.json()["message"] == EDIT_FORBIDDEN_MESSAGE
