from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/")
def health_check():

    return {
        "status": "healthy",
        "service": "smart-notification-hub"
    }


@router.get("/ready")
def readiness_check():

    return {
        "ready": True
    }