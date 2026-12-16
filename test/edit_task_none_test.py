import pytest
import allure
import requests
from faker import Faker
from config import BASE_URL


fake = Faker()


@pytest.mark.xfail(
    reason="R0001: возвращается статус-код 200, задача создаётся"
)
@allure.title("Редактирование задачи")
@allure.story("CRUD: Update")
@allure.severity(allure.severity_level.NORMAL)
def test_edit_none():
    with allure.step("Создать задачу"):
        body = {"title": fake.sentence(), "completed": False}
        response = requests.post(BASE_URL, json=body)
        task_id = response.json()["id"]

    with allure.step("Обновить title(none) задачи"):
        body = {"title": ""}
        response = requests.patch(f"{BASE_URL}{task_id}", json=body)

    with allure.step("Проверить статус-код 400"):
        assert response.status_code == 400
