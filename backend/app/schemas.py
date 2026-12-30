import re
from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, field_validator


# ---------- login and register ----------
class RegisterIn(BaseModel):
    username: str = Field(min_length=3, max_length=30, pattern=r"^[A-Za-z0-9_]+$")
    email: EmailStr
    password: str = Field(min_length=6, max_length=50)


class LoginIn(BaseModel):
    username: str = Field(max_length=30)
    password: str = Field(max_length=50)


class UserOut(BaseModel):
    id: int
    username: str
    email: str
    role: str

    model_config = {"from_attributes": True}


class TokenOut(BaseModel):
    access_token: str
    user: UserOut


# ---------- parking lots ----------
class LotIn(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    address: str = Field(min_length=3, max_length=255)
    pin_code: str = Field(pattern=r"^\d{6}$")
    price_per_hour: float = Field(gt=0)
    number_of_spots: int = Field(ge=1, le=200)


class LotOut(BaseModel):
    id: int
    name: str
    address: str
    pin_code: str
    price_per_hour: float
    number_of_spots: int
    occupied: int
    available: int


class SpotOut(BaseModel):
    id: int
    spot_number: int
    status: str
    vehicle_number: str | None = None
    username: str | None = None


class LotDetailOut(LotOut):
    spots: list[SpotOut]


# ---------- bookings ----------
class BookIn(BaseModel):
    lot_id: int
    vehicle_number: str

    @field_validator("vehicle_number")
    @classmethod
    def check_vehicle(cls, value):
        value = " ".join(value.upper().split())
        if not re.fullmatch(r"[A-Z0-9][A-Z0-9 -]{3,14}", value):
            raise ValueError("Enter a valid vehicle number like MH12 AB 1234")
        return value


class ReservationOut(BaseModel):
    id: int
    lot_name: str
    spot_number: int
    vehicle_number: str
    username: str
    status: str
    price_per_hour: float
    created_at: datetime
    parking_timestamp: datetime | None = None
    leaving_timestamp: datetime | None = None
    parking_cost: float


# ---------- admin and summary ----------
class AdminUserOut(BaseModel):
    id: int
    username: str
    email: str
    bookings: int
    spent: float


class NameValue(BaseModel):
    name: str
    value: float


class AdminStats(BaseModel):
    total_lots: int
    total_users: int
    total_bookings: int
    total_revenue: float
    lots: list[LotOut]
    revenue_by_lot: list[NameValue]


class UserStats(BaseModel):
    total_bookings: int
    total_spent: float
    total_hours: float
    bookings_by_lot: list[NameValue]
