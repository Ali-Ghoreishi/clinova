from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def list_patients():
    return {"message": "Patients list"}