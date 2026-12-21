# API-тесты сервиса «Доска объявлений»

Автотесты на Python, requests и pytest с отчётом Allure.

## Структура

- `urls.py` — адреса запросов
- `data.py` — тестовые данные
- `generators.py` — генерация email
- `user_api.py`, `listing_api.py` — методы запросов к API
- `test/` — тесты по функциональностям
- `allure_results/` — результаты прогона

## Запуск

    pip install -r requirements.txt
    pytest test --alluredir=allure_results
    allure serve allure_results

## Особенности стенда

Пользователей через API удалить нельзя, поэтому тесты создают новых с уникальным email.
Объявления после тестов удаляются.
