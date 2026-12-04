import httpx
import pytest
import respx

pytestmark = pytest.mark.smoke


@respx.mock
def test_list_users(api_client):
    respx.get("http://localhost:8000/users").mock(
        return_value=httpx.Response(200, json=[{"id": 1, "name": "neo"}])
    )

    r = api_client.get("/users")

    assert r.status_code == 200
    assert r.json() == [{"id": 1, "name": "neo"}]


@respx.mock
def test_create_user(api_client):
    route = respx.post("http://localhost:8000/users").mock(
        return_value=httpx.Response(201, json={"id": 2, "name": "trinity"})
    )

    r = api_client.post("/users", json={"name": "trinity"})

    assert r.status_code == 201
    assert route.called
    assert r.json()["id"] == 2
