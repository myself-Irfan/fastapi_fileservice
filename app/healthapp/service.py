from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.logger import get_logger

logger = get_logger(__name__)


class HealthService:
    def __init__(self, db: Session):
        self.db = db

    def is_db_ready(self) -> bool:
        try:
            self.db.execute(select(1))
        except SQLAlchemyError:
            logger.warning("readiness check failed: database unreachable", exc_info=True)
            return False
        return True
