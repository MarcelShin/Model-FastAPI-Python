from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def get_auth():
    """
    That's the default auth route. All routes need authentication.
    """
    return {"message": "Welcome to the auth page", "authenticated": True}