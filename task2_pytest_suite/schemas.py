"""Pydantic models for schema validation (extra fields are rejected)."""
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

Email = Annotated[str, Field(pattern=r"^\S+@\S+\.\S+$")]  # text@text.text, no spaces


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Post(StrictModel):
    userId: int
    id: int
    title: str
    body: str


class Comment(StrictModel):
    postId: int
    id: int
    name: str
    email: Email
    body: str


class Geo(StrictModel):
    lat: str
    lng: str


class Address(StrictModel):
    street: str
    suite: str
    city: str
    zipcode: str
    geo: Geo


class Company(StrictModel):
    name: str
    catchPhrase: str
    bs: str


class User(StrictModel):
    id: int
    name: str
    username: str
    email: Email
    address: Address
    phone: str
    website: str
    company: Company
