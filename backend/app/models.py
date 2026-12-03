from sqlalchemy import (Boolean, Column, DateTime, Float, ForeignKey, Integer,
                        String, UniqueConstraint, func)

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(30), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(10), default="user")  # "admin" or "user"
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class ParkingLot(Base):
    __tablename__ = "parking_lots"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    address = Column(String(255), nullable=False)
    pin_code = Column(String(10), nullable=False)
    price_per_hour = Column(Float, nullable=False)
    number_of_spots = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)  # False means the lot was deleted
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class ParkingSpot(Base):
    __tablename__ = "parking_spots"
    __table_args__ = (UniqueConstraint("lot_id", "spot_number"),)

    id = Column(Integer, primary_key=True)
    lot_id = Column(Integer, ForeignKey("parking_lots.id"), index=True, nullable=False)
    spot_number = Column(Integer, nullable=False)
    # A = available, O = occupied, R = removed
    status = Column(String(1), default="A")


class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True)
    spot_id = Column(Integer, ForeignKey("parking_spots.id"), index=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    vehicle_number = Column(String(15), nullable=False)
    status = Column(String(10), default="reserved")  # reserved, parked, completed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    parking_timestamp = Column(DateTime(timezone=True))
    leaving_timestamp = Column(DateTime(timezone=True))
    parking_cost = Column(Float, default=0)
