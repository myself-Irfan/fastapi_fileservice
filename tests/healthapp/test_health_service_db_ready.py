import pytest
from sqlalchemy.exc import OperationalError

from app.healthapp.service import HealthService


@pytest.mark.unit
@pytest.mark.healthapp
class TestHealthServiceDbReady:
    def test_db_ready_true_when_query_succeeds(self, mock_db_session):
        assert HealthService(db=mock_db_session).is_db_ready() is True
        mock_db_session.execute.assert_called_once()

    def test_db_ready_false_when_db_unreachable(self, mock_db_session):
        mock_db_session.execute.side_effect = OperationalError("select 1", {}, Exception("connection refused"))

        assert HealthService(db=mock_db_session).is_db_ready() is False

    def test_db_ready_against_real_db(self, db_session):
        assert HealthService(db=db_session).is_db_ready() is True
