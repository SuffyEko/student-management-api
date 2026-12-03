from typing import Annotated
from pydantic import BaseModel, ConfigDict, StringConstraints


NonEmptyString = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1)
]

class StudentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: NonEmptyString
    course: NonEmptyString

class UpdateStudent(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    name: NonEmptyString | None = None
    course: NonEmptyString | None = None