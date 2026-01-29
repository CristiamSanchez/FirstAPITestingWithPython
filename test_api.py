import time
import pytest
import requests
from config import BASE_URL
import logging
from pathlib import Path

LOG_FILE = Path(__file__).with_name("evidence.log")
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    filemode="a",
    force=True
)

def log_step(msg: str):
    logging.info(f"[STEP] {msg}")
def log_expected(msg: str):
    logging.info(f"[EXPECTED] {msg}")
def log_actual(msg: str):
    logging.info(f"[ACTUAL] {msg}")

def test_get_users():
    url = f"{BASE_URL}/users"

    log_step("Send GET request to /users")
    log_expected("Status code should be 200")

    response = requests.get(url, timeout=10)

    log_actual(f"URL: {url}")
    log_actual(f"Status code: {response.status_code}")

    assert response.status_code == 200

    data = response.json()
    log_actual(f"Response items: {len(data)}")

    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "email" in data[0]


def test_create_post():
    url = f"{BASE_URL}/posts"
    payload = {"title": "QA test", "body": "Hello from pytest", "userId": 1}

    log_step("Send POST request to /posts")
    log_expected("Status code should be 201")

    response = requests.post(url, json=payload, timeout=10)

    log_actual(f"URL: {url}")
    log_actual(f"Payload: {payload}")
    log_actual(f"Status code: {response.status_code}")

    assert response.status_code == 201

    data = response.json()
    log_actual(f"Response JSON keys: {list(data.keys())}")

    assert "id" in data
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]


def test_update_post():
    post_id = 1
    url = f"{BASE_URL}/posts/{post_id}"
    payload = {"id": post_id, "title": "Updated", "body": "Updated body", "userId": 1}

    log_step("Send PUT request to /posts/1")
    log_expected("Status code should be 200")

    response = requests.put(url, json=payload, timeout=10)

    log_actual(f"URL: {url}")
    log_actual(f"Payload: {payload}")
    log_actual(f"Status code: {response.status_code}")

    assert response.status_code == 200

    data = response.json()
    log_actual(f"Returned title: {data.get('title')}")

    assert data["id"] == post_id
    assert data["title"] == "Updated"


def test_delete_post():
    post_id = 1
    url = f"{BASE_URL}/posts/{post_id}"

    log_step("Send DELETE request to /posts/1")
    log_expected("Status code should be 200")

    response = requests.delete(url, timeout=10)

    log_actual(f"URL: {url}")
    log_actual(f"Status code: {response.status_code}")

    assert response.status_code == 200


@pytest.fixture(autouse=True)
def evidence_logger(request):
    test_name = request.node.name
    start = time.time()
    logging.info("=" * 70)
    logging.info(f"[TEST START] {test_name}")
    yield  # aquí corre el test
    elapsed_ms = int((time.time() - start) * 1000)
    logging.info(f"[TEST END] {test_name} | duration={elapsed_ms}ms")




