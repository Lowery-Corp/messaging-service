from fastapi import APIRouter

from api.v1.endpoints import auth, health

api_router = APIRouter()

# Authentication is the only product API retained in the blank slate.
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])

# Operational probes remain available so Docker Compose and deployment
# platforms can determine whether the service is alive and ready.
api_router.include_router(health.router, prefix="/health", tags=["health"])
