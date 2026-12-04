from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=2)
    dept: str = Field(min_length=2)


class StudentUpdate(BaseModel):
    name: str = Field(min_length=2)
    dept: str = Field(min_length=2)


class StudentResponse(BaseModel):
    id: int
    name: str
    dept: str

    model_config = ConfigDict(from_attributes=True)


class MessageCreate(BaseModel):
    sender: str = Field(min_length=2)
    content: str = Field(min_length=1)


class MessageResponse(BaseModel):
    id: int
    sender: str
    content: str

    model_config = ConfigDict(from_attributes=True)
