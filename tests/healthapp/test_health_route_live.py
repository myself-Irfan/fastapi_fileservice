import pytest
from fastapi import status


@pytest.mark.integration
@pytest.mark.healthapp
class TestLiveRoute:
    _url = "/health/live"

    def test_live_returns_ok(self, client):
        response = client.get(self._url)

        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {"status": "ok"}

    def test_live_needs_no_auth(self, client):
        response = client.get(self._url, headers={"Authorization": "Bearer invalid"})

        assert response.status_code == status.HTTP_200_OK

    def test_live_not_in_openapi(self, client):
        paths = client.get("/openapi.json").json()["paths"]

        assert self._url not in paths
