from fastapi import APIRouter, Request

from app.rate_limiter import limiter
from app.config import settings

from app.userapp.model import UserLogin, LoginResponse, LoginTokenData
from app.userapp.dependencies import DependsUserService


router = APIRouter()


@router.post(
    '/login',
    response_model=LoginResponse,
    summary='Logs in a user with credentials',
    description='Take credentials and return access and refresh token for successful login',
    responses={
        200: {
            'description': 'User successfully logged in',
            'model': LoginResponse
        },
        401: {'description': 'Invalid credentials'},
        429: {'description': 'Too many requests'},
        500: {'description': 'Internal server error'}
    }
)
@limiter.limit(f"{settings.login_limit_per_minute}/minute")
def login_user(request: Request, user_data: UserLogin, user_service: DependsUserService) -> LoginResponse:
    access_token, refresh_token = user_service.login_user(user_data.email, user_data.password)

    return LoginResponse(
        message="Login successful",
        data=LoginTokenData(access_token=access_token, refresh_token=refresh_token),
    )
