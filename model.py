from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Table
from database.database import Base

booking = Table(
    'bookings',
    Base.metadata,
    Column("id", Integer, primary_key=True),
    Column('driver_id', Integer, ForeignKey('driver.id')),
    Column('car_id', Integer, ForeignKey('car.id'))
)

class FleetModel(Base):
    __tablename__ = 'fleet'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    drivers = relationship('DriverModel', back_populates='fleet')
    
class DriverModel(Base):
    __tablename__ = 'driver'

    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20))

    fleet_id = Column(Integer, ForeignKey('fleet.id'))

    fleet = relationship('FleetModel', back_populates='drivers')

    cars = relationship('CarModel', secondary=booking, back_populates='drivers')

class CarModel(Base):
    __tablename__ = 'car'
    
    id = Column(Integer, primary_key=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20))

    drivers = relationship('DriverModel', secondary=booking, back_populates='cars')