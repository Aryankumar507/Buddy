from fastapi import APIRouter, Depends

from app.api.deps import verify_token
from app.schemas.pet import PetState

router = APIRouter(tags=["pet"], dependencies=[Depends(verify_token)])
_current = PetState()  # one user, so memory is enough


@router.get("/pet", response_model=PetState)
def read_pet() -> PetState:
    return _current


@router.put("/pet", response_model=PetState)
def update_pet(body: PetState) -> PetState:
    global _current
    _current = body
    return _current
