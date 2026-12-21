import allure

from data import LISTING_DELETED_MESSAGE
from listing_api import create_listing, delete_listing, get_own_listings
from data import LISTING


@allure.feature("Удаление объявления")
class TestDeleteListing:

    @allure.title("Объявление успешно удаляется")
    def test_delete_listing_by_owner_returns_ok(self, user):
        listing_id = create_listing(user["token"], LISTING).json()["id"]
        response = delete_listing(user["token"], listing_id)

        assert response.status_code == 200
        assert response.json()["message"] == LISTING_DELETED_MESSAGE

    @allure.title("Удалённого объявления нет в списке объявлений пользователя")
    def test_deleted_listing_not_in_own_listings(self, user):
        listing_id = create_listing(user["token"], LISTING).json()["id"]
        delete_listing(user["token"], listing_id)
        offers = get_own_listings(user["token"]).json()["offers"]

        assert listing_id not in [offer["id"] for offer in offers]
