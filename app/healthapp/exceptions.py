from fastapi import status

from app.exceptions import AppException


class ServiceUnavailableException(AppException):
    """
    a dependency the service needs (e.g. the database) is not reachable
    """
    def __init__(self, message: str):
        super().__init__(message, status_code=status.HTTP_503_SERVICE_UNAVAILABLE)
