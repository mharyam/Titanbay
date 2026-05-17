INVESTOR_PAYLOAD = {
    "name": "Jane Smith",
    "investor_type": "Individual",
    "email": "jane@example.com",
}


def test_list_investors_empty(client):
    response = client.get("/investors")
    assert response.status_code == 200
    assert response.json() == []


def test_create_investor(client):
    response = client.post("/investors", json=INVESTOR_PAYLOAD)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == INVESTOR_PAYLOAD["name"]
    assert data["email"] == INVESTOR_PAYLOAD["email"]
    assert data["investor_type"] == "Individual"
    assert "id" in data
    assert "created_at" in data


def test_create_investor_duplicate_email(client):
    client.post("/investors", json=INVESTOR_PAYLOAD)
    response = client.post("/investors", json=INVESTOR_PAYLOAD)
    assert response.status_code == 400


def test_create_investor_invalid_type(client):
    payload = {**INVESTOR_PAYLOAD, "investor_type": "Unknown"}
    response = client.post("/investors", json=payload)
    assert response.status_code == 422


def test_create_investor_invalid_email(client):
    payload = {**INVESTOR_PAYLOAD, "email": "not-an-email"}
    response = client.post("/investors", json=payload)
    assert response.status_code == 422


def test_list_investors_after_create(client):
    client.post("/investors", json=INVESTOR_PAYLOAD)
    response = client.get("/investors")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_create_investor_family_office_type(client):
    payload = {
        **INVESTOR_PAYLOAD,
        "investor_type": "Family Office",
        "email": "family@office.com",
    }
    response = client.post("/investors", json=payload)
    assert response.status_code == 201
    assert response.json()["investor_type"] == "Family Office"


def test_create_investor_institution_type(client):
    payload = {
        **INVESTOR_PAYLOAD,
        "investor_type": "Institution",
        "email": "inst@example.com",
    }
    response = client.post("/investors", json=payload)
    assert response.status_code == 201
    assert response.json()["investor_type"] == "Institution"


def test_create_investor_missing_name(client):
    payload = {"investor_type": "Individual", "email": "no-name@example.com"}
    response = client.post("/investors", json=payload)
    assert response.status_code == 422


def test_create_investor_missing_email(client):
    payload = {"name": "No Email", "investor_type": "Individual"}
    response = client.post("/investors", json=payload)
    assert response.status_code == 422


def test_create_investor_missing_type(client):
    payload = {"name": "No Type", "email": "notype@example.com"}
    response = client.post("/investors", json=payload)
    assert response.status_code == 422
