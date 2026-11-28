from turtle import st

from pydantic import BaseModel, Field, EmailStr
from typing import Annotated

class studentCreate(BaseModel):
    name : Annotated[str, Field(min_length=2, max_length=30, description='Enter your full name')]
    email :Annotated[EmailStr, Field(description='Your work email')]
    department : Annotated[str, Field(min_length=2, max_length=30, description='Your Department')]
    semester : Annotated[int, Field(ge=1, le=8, description='Enter semester between 1 and 8')]

class studentUpdate(BaseModel):
    name : Annotated[str, Field(min_length=2, max_length=30, description='Enter your full name')]
    email : Annotated[EmailStr, Field(description='Your work email')]
    department : Annotated[str, Field(min_length=2, max_length=30, description='Your Department')]
    semester : Annotated[str, Field(min_length=2, max_length=10, description='Your Current Semester')]

from pydantic import BaseModel, Field
from typing import Annotated

# class studentCreate(BaseModel):
#     name: Annotated[str,Field(min_length=2, max_length=30)]
#     email: str
#     department: Annotated[str,Field(min_length=2, max_length=30)]
#     semester: Annotated[int,Field(ge=1, le=8)]


