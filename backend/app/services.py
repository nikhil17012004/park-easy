from sqlalchemy import case, func
from sqlalchemy.orm import Session

from app.cache import cache_get, cache_set
from app.models import ParkingLot, ParkingSpot, Reservation, User
from app.schemas import LotOut, ReservationOut

LOTS_KEY = "lots"


def get_lots(db: Session):
    """All active lots with occupied/available counts. Cached in Redis for 5 minutes."""
    cached = cache_get(LOTS_KEY)
    if cached is not None:
        return cached

    occupied = func.coalesce(func.sum(case((ParkingSpot.status == "O", 1), else_=0)), 0)
    rows = (
        db.query(ParkingLot, occupied)
        .outerjoin(ParkingSpot, ParkingSpot.lot_id == ParkingLot.id)
        .filter(ParkingLot.is_active.is_(True))
        .group_by(ParkingLot.id)
        .order_by(ParkingLot.id)
        .all()
    )

    lots = []
    for lot, occ in rows:
        occ = int(occ)
        item = LotOut(
            id=lot.id,
            name=lot.name,
            address=lot.address,
            pin_code=lot.pin_code,
            price_per_hour=lot.price_per_hour,
            number_of_spots=lot.number_of_spots,
            occupied=occ,
            available=lot.number_of_spots - occ,
        )
        lots.append(item.model_dump())

    cache_set(LOTS_KEY, lots)
    return lots


def get_lot(db: Session, lot_id: int):
    for lot in get_lots(db):
        if lot["id"] == lot_id:
            return lot
    return None


def reservation_query(db: Session):
    """Reservations joined with spot, lot and user, so we can show names."""
    return (
        db.query(
            Reservation,
            ParkingSpot.spot_number,
            ParkingLot.name,
            ParkingLot.price_per_hour,
            User.username,
        )
        .join(ParkingSpot, Reservation.spot_id == ParkingSpot.id)
        .join(ParkingLot, ParkingSpot.lot_id == ParkingLot.id)
        .join(User, Reservation.user_id == User.id)
    )


def to_reservation_out(row):
    r, spot_number, lot_name, price, username = row
    return ReservationOut(
        id=r.id,
        lot_name=lot_name,
        spot_number=spot_number,
        vehicle_number=r.vehicle_number,
        username=username,
        status=r.status,
        price_per_hour=price,
        created_at=r.created_at,
        parking_timestamp=r.parking_timestamp,
        leaving_timestamp=r.leaving_timestamp,
        parking_cost=r.parking_cost,
    )


def get_reservation(db: Session, reservation_id: int):
    row = reservation_query(db).filter(Reservation.id == reservation_id).first()
    return to_reservation_out(row)
