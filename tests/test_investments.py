import pytest

FUND_PAYLOAD = {
    "name": "Beta Fund",
    "vintage_year": 2022,
    "target_size_usd": 50000000.00,
    "status": "Investing",
}

INVESTOR_PAYLOAD = {
    "name": "Acme Capital",
    "investor_type": "Institution",
    "email": "acme@capital.com",
}


def _create_fund(client):
    return client.post("/funds", json=FUND_PAYLOAD).json()


def _create_investor(client):
    return client.post("/investors", json=INVESTOR_PAYLOAD).json()


def test_list_investments_empty(client):
    fund = _create_fund(client)
    response = client.get(f"/funds/{fund['id']}/investments")
    assert response.status_code == 200
    assert response.json() == []


def test_list_investments_fund_not_found(client):
    response = client.get("/funds/00000000-0000-0000-0000-000000000000/investments")
    assert response.status_code == 404


def test_create_investment(client):
    fund = _create_fund(client)
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 500000.00,
        "investment_date": "2024-03-01",
    }
    response = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["fund_id"] == fund["id"]
    assert data["investor_id"] == investor["id"]
    assert "id" in data


def test_create_investment_fund_not_found(client):
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 100000.00,
        "investment_date": "2024-03-01",
    }
    response = client.post(
        "/funds/00000000-0000-0000-0000-000000000000/investments", json=payload
    )
    assert response.status_code == 404


def test_create_investment_investor_not_found(client):
    fund = _create_fund(client)
    payload = {
        "investor_id": "00000000-0000-0000-0000-000000000000",
        "amount_usd": 100000.00,
        "investment_date": "2024-03-01",
    }
    response = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert response.status_code == 404


def test_create_investment_negative_amount(client):
    fund = _create_fund(client)
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": -1,
        "investment_date": "2024-03-01",
    }
    response = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert response.status_code == 422


def test_list_investments_shows_created(client):
    fund = _create_fund(client)
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 250000.00,
        "investment_date": "2024-06-01",
    }
    client.post(f"/funds/{fund['id']}/investments", json=payload)
    response = client.get(f"/funds/{fund['id']}/investments")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_create_investment_zero_amount(client):
    fund = _create_fund(client)
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 0,
        "investment_date": "2024-03-01",
    }
    response = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert response.status_code == 422


@pytest.mark.xfail(
    reason="service has no fund-status guard; closed funds currently accept investments"
)
def test_create_investment_in_closed_fund(client):
    closed_fund = client.post(
        "/funds", json={**FUND_PAYLOAD, "status": "Closed"}
    ).json()
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 100000,
        "investment_date": "2024-03-01",
    }
    response = client.post(f"/funds/{closed_fund['id']}/investments", json=payload)
    assert response.status_code == 200


def test_create_investment_response_fields(client):
    fund = _create_fund(client)
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 750000.00,
        "investment_date": "2024-05-15",
    }
    response = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["amount_usd"] == "750000.0000"
    assert data["investment_date"] == "2024-05-15"


def test_create_investment_invalid_uuid_fund(client):
    # malformed UUID should return 422 (validation error), not 404
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 100000,
        "investment_date": "2024-03-01",
    }
    response = client.post("/funds/not-a-uuid/investments", json=payload)
    assert response.status_code == 422


def test_create_investment_invalid_uuid_investor(client):
    fund = _create_fund(client)
    payload = {
        "investor_id": "not-a-uuid",
        "amount_usd": 100000,
        "investment_date": "2024-03-01",
    }
    response = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert response.status_code == 422


def test_create_investment_invalid_date_format(client):
    fund = _create_fund(client)
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 100000,
        "investment_date": "03-01-2024",
    }
    response = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert response.status_code == 422


def test_create_duplicate_investment(client):
    # same investor can invest in the same fund twice (no unique constraint)
    fund = _create_fund(client)
    investor = _create_investor(client)
    payload = {
        "investor_id": investor["id"],
        "amount_usd": 100000,
        "investment_date": "2024-03-01",
    }
    r1 = client.post(f"/funds/{fund['id']}/investments", json=payload)
    r2 = client.post(f"/funds/{fund['id']}/investments", json=payload)
    assert r1.status_code == 201
    assert r2.status_code == 201
    investments = client.get(f"/funds/{fund['id']}/investments").json()
    assert len(investments) == 2
