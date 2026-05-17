FUND_PAYLOAD = {
    "name": "Alpha Growth Fund",
    "vintage_year": 2023,
    "target_size_usd": 100000000.00,
    "status": "Fundraising",
}


def test_list_funds_empty(client):
    response = client.get("/funds")
    assert response.status_code == 200
    assert response.json() == []


def test_create_fund(client):
    response = client.post("/funds", json=FUND_PAYLOAD)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == FUND_PAYLOAD["name"]
    assert data["vintage_year"] == FUND_PAYLOAD["vintage_year"]
    assert data["status"] == "Fundraising"
    assert "id" in data
    assert "created_at" in data


def test_list_funds_after_create(client):
    client.post("/funds", json=FUND_PAYLOAD)
    response = client.get("/funds")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_fund_by_id(client):
    created = client.post("/funds", json=FUND_PAYLOAD).json()
    response = client.get(f"/funds/{created['id']}")
    assert response.status_code == 200
    assert response.json()["id"] == created["id"]


def test_get_fund_not_found(client):
    response = client.get("/funds/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404


def test_update_fund(client):
    created = client.post("/funds", json=FUND_PAYLOAD).json()
    update_payload = {**FUND_PAYLOAD, "id": created["id"], "status": "Investing"}
    response = client.put("/funds", json=update_payload)
    assert response.status_code == 200
    assert response.json()["status"] == "Investing"


def test_update_fund_not_found(client):
    payload = {**FUND_PAYLOAD, "id": "00000000-0000-0000-0000-000000000000"}
    response = client.put("/funds", json=payload)
    assert response.status_code == 404


def test_create_fund_invalid_status(client):
    payload = {**FUND_PAYLOAD, "status": "InvalidStatus"}
    response = client.post("/funds", json=payload)
    assert response.status_code == 422


def test_create_fund_negative_target(client):
    payload = {**FUND_PAYLOAD, "target_size_usd": -1}
    response = client.post("/funds", json=payload)
    assert response.status_code == 422


def test_create_fund_zero_target(client):
    payload = {**FUND_PAYLOAD, "target_size_usd": 0}
    response = client.post("/funds", json=payload)
    assert response.status_code == 422


def test_create_fund_closed_status(client):
    payload = {**FUND_PAYLOAD, "status": "Closed"}
    response = client.post("/funds", json=payload)
    assert response.status_code == 201
    assert response.json()["status"] == "Closed"


def test_create_fund_investing_status(client):
    payload = {**FUND_PAYLOAD, "status": "Investing"}
    response = client.post("/funds", json=payload)
    assert response.status_code == 201
    assert response.json()["status"] == "Investing"


def test_create_fund_missing_name(client):
    payload = {k: v for k, v in FUND_PAYLOAD.items() if k != "name"}
    response = client.post("/funds", json=payload)
    assert response.status_code == 422


def test_create_fund_missing_status(client):
    payload = {k: v for k, v in FUND_PAYLOAD.items() if k != "status"}
    response = client.post("/funds", json=payload)
    assert response.status_code == 422
