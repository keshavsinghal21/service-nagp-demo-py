from fastapi import APIRouter, Query
from schemas.person_schema import PersonCreate
from services.person_service import PersonService

router = APIRouter(prefix="/person", tags=["Person"])


@router.get("/")
def get_persons(name: str = Query(None)):
    if name:
        return PersonService.get_by_name(name)
    return PersonService.get_all()


@router.post("/create")
def create_person(person: PersonCreate):
    person_id = PersonService.create(person)
    return {"message": "created", "id": person_id}