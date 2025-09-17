from fastapi import APIRouter
from sqlalchemy.testing.pickleable import Order

order_router = APIRouter(prefix="/orders", tags=["orders"])

@order_router.get("/")
async def get_orders():
    """
    That's the default order route.
    """
    return {"message:": "Route Orders!"}