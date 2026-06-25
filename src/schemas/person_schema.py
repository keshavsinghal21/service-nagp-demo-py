from pydantic import BaseModel

class PersonCreate(BaseModel):
    name: str
    city: str
    age: int
    technology: str


class PersonResponse(BaseModel):
    id: int
    name: str
    city: str
    age: int
    technology: str