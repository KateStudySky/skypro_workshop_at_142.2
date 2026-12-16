import allure
import pytest
import requests
from config import BASE_URL


@allure.title("Создание задачи с пустым названием")
@allure.story("CRUD: Create")
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.xfail(
    reason="R0001: возвращается статус-код 200, задача создаётся",
    strict=True,
)
def test_add_empty_title():
    title = ""
    body = {"title": title, "completed": False}

    with allure.step("Отправить POST-запрос на создание задачи"):
        response = requests.post(BASE_URL, json=body)

    with allure.step("Проверить статус-код 400"):
        assert response.status_code == 400
