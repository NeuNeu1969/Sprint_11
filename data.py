from pathlib import Path

APP_DIR = Path(__file__).parent
PHOTO_PATH = APP_DIR / "assets" / "photo.png"

USER_PASSWORD = "Test12345"

CATEGORIES = ["Авто", "Книги", "Садоводство", "Хобби", "Технологии"]

LISTING = {
    "name": "Велосипед",
    "category": "Авто",
    "condition": "used",
    "city": "Москва",
    "description": "Почти не катались",
    "price": "5000",
}

NEW_LISTING_PRICE = "4500"

EMAIL_ALREADY_USED_MESSAGE = "Почта уже используется"
LISTING_DELETED_MESSAGE = "Объявление удалено успешно"
EDIT_FORBIDDEN_MESSAGE = "Оффер не найден или у вас нет прав на его редактирование"
