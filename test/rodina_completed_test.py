import allure
import requests
import pytest
from faker import Faker
from config import BASE_URL


fake = Faker()


@allure.title("Редактирование новой задачи, длинное название")
@allure.story("CRUD: Update")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.xfail()
def test_edit_long():
    with allure.step("Создать задачу"):
        body = {"title": "A", "completed": False}
        response = requests.post(BASE_URL, json=body)
        task_id = response.json()["id"]

    with allure.step("Обновить title задачи"):
        new_title = "Ясность нашей позиции очевидна: постоянное " \
            "информационно-пропагандистское обеспечение нашей деятельности " \
            "предопределяет высокую востребованность вывода текущих активов." \
            "Задача организации, в особенности же современная методология " \
            "разработки предоставляет широкие возможности для системы " \
            "обучения кадров, соответствующей насущным потребностям. " \
            "Вот вам яркий пример современных тенденций — разбавленное " \
            "изрядной долей эмпатии, рациональное мышление прекрасно " \
            "подходит для реализации укрепления моральных ценностей."
        body = {"title": new_title}
        response = requests.patch(f"{BASE_URL}{task_id}", json=body)

    with allure.step("Проверить статус-код 200"):
        assert response.status_code == 200

    with allure.step("Получить задачу и проверить новый title"):
        response = requests.get(f"{BASE_URL}{task_id}")
        assert response.status_code == 200
        assert response.json()["title"] == new_title
