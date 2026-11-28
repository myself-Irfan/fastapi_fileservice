import pytest
from fastapi import status

from app.healthapp.service import HealthService


@pytest.mark.integration
@pytest.mark.healthapp
class TestReadyRoute:
    _url = "/health/ready"

    def test_ready_returns_ok_when_db_reachable(self, client):
        response = client.get(self._url)

        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {"status": "ok"}

    def test_ready_returns_503_when_db_unreachable(self, client, mocker):
        mocker.patch.object(HealthService, "is_db_ready", return_value=False)

        response = client.get(self._url)

        assert response.status_code == status.HTTP_503_SERVICE_UNAVAILABLE
        assert response.json() == {"detail": "database unavailable"}

    def test_ready_needs_no_auth(self, client):
        response = client.get(self._url, headers={"Authorization": "Bearer invalid"})

        assert response.status_code == status.HTTP_200_OK

    def test_ready_not_in_openapi(self, client):
        paths = client.get("/openapi.json").json()["paths"]

        assert self._url not in paths
