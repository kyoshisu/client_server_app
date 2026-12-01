from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# 1. Шаблонный сценарий: полный цикл CRUD
def test_full_crud_cycle():
    # Создание
    create_resp = client.post(
        "/tasks/",
        json={"title": "Изучить FastAPI", "description": "Сделать проект", "status": "new"}
    )
    assert create_resp.status_code == 200
    data = create_resp.json()
    assert data["title"] == "Изучить FastAPI"
    task_id = data["id"]

    # Чтение списка
    get_resp = client.get("/tasks/")
    assert get_resp.status_code == 200
    assert any(t["id"] == task_id for t in get_resp.json())

    # Обновление
    update_resp = client.put(
        f"/tasks/{task_id}",
        json={"title": "Изучить FastAPI", "description": "Проект готов", "status": "done"}
    )
    assert update_resp.status_code == 200
    assert update_resp.json()["status"] == "done"

    # Удаление
    delete_resp = client.delete(f"/tasks/{task_id}")
    assert delete_resp.status_code == 200


# 2. Граничный случай: обращение к несуществующей задаче (ошибка 404)
def test_not_found_task():
    response_put = client.put(
        "/tasks/999999",
        json={"title": "Нет такой", "description": "", "status": "new"}
    )
    assert response_put.status_code == 404

    response_del = client.delete("/tasks/999999")
    assert response_del.status_code == 404


# 3. Граничный случай: отправка невалидных данных (ошибка 422)
def test_invalid_payload():
    # Не передано обязательное поле title
    response = client.post("/tasks/", json={"description": "Без заголовка"})
    assert response.status_code == 422


# 4. Тест второго протокола: WebSocket
def test_websocket_broadcast():
    with client.websocket_connect("/ws") as ws1:
        with client.websocket_connect("/ws") as ws2:
            ws1.send_text("Привет из теста!")
            assert ws1.receive_text() == "Новое уведомление: Привет из теста!"
            assert ws2.receive_text() == "Новое уведомление: Привет из теста!"
