from  .db import Base
from sqlalchemy.orm import Mapped, mapped_column,relationship
from sqlalchemy import Integer, String, Enum,Date,ForeignKey,Text,Boolean,DateTime
from typing import Optional,List
from enum import Enum as PyEnum
from datetime import date,datetime

class RoleChoice(str , PyEnum):
    guest = 'guest'
    host = 'host'


class UserProfile(Base):
    __tablename__ = 'profile'
    id : Mapped [int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    first_name: Mapped [str] = mapped_column(String(30))
    last_name: Mapped [str] = mapped_column(String(30))
    username: Mapped [str] = mapped_column(String,unique= True)
    password: Mapped [str] = mapped_column(String,unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer,nullable= True)
    phone_number: Mapped[int] = mapped_column(Integer,nullable= True)
    avatar: Mapped [str] = mapped_column(String)
    role: Mapped[RoleChoice] = mapped_column(Enum(RoleChoice),default= RoleChoice.host)
    date_registered: Mapped [date] = mapped_column(Date,default= date.today)
    properties: Mapped[List['Property']] = relationship(back_populates='owner', cascade='all,delete-orphan')


class Amenity(Base):
    __tablename__ = 'amenity'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped [str] = mapped_column(String (20))
    icona: Mapped [str] = mapped_column(String)
    amenity: Mapped[List['Property']] = relationship(back_populates= 'amenities',cascade= 'all,delete-orphan')


class City(Base):
    city_name: Mapped[str] = mapped_column(String (20))


class PropertytypeChoice (str ,PyEnum ):
    квартира = 'квартира'
    дом = 'дом'
    студия = 'студия'


class RulesChoice(str , PyEnum):
    nosmoking = 'Курение запрещено'
    animal = 'домашние животные разрешено'

class Property(Base):
    __tablename__='property'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped [str] = mapped_column(String (255))
    description: Mapped [str] = mapped_column(Text)
    price_per_night: Mapped [int] = mapped_column(Integer)
    city: Mapped [str] = mapped_column(String (100))
    address: Mapped [str] = mapped_column(String (255))
    property_type: Mapped[PropertytypeChoice] = mapped_column(Enum (PropertytypeChoice))
    rules: Mapped [RulesChoice]=mapped_column(Enum (RulesChoice))
    max_guests: Mapped [int] = mapped_column(Integer)
    bedrooms: Mapped [int] = mapped_column(Integer)
    bathrooms: Mapped [int]= mapped_column(Integer)
    owner: Mapped[UserProfile] = relationship(back_populates='properties')
    amenities: Mapped[Amenity] = relationship(back_populates = 'amenity')
    is_active: Mapped[bool] = mapped_column(Boolean)
    created_date: Mapped[datetime] = mapped_column(DateTime,default= datetime.utcnow())
    images: Mapped[List['PropertyImage']] = relationship(back_populates = 'property',cascade= 'all,delete-orphan')

class PropertyImage(Base):
    __tablename__= 'propertyimage'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    property: Mapped[Property] = relationship(back_populates = 'images')
    image: Mapped[str] = mapped_column(String)


class StatusChoice(str,PyEnum):
    pending = 'pending'
    approved = 'approved'
    rejected = 'rejected'
    cancelled = 'cancelled'




class Booking(Base):
    property: Mapped[Property] = relationship(Property, back_populates= 'bookings')
    guest: Mapped[UserProfile] = relationship(UserProfile,back_populates= 'bookings')
    check_in: Mapped[date] = mapped_column(Date,default= date.today())
    check_out: Mapped[date] = mapped_column(Date ,default= date.today())
    status: Mapped[StatusChoice] = mapped_column(Enum(StatusChoice))

    property = models.ForeignKey(Property,on_delete=models.CASCADE,related_name='bookings')
    guest = models.ForeignKey(Profile,on_delete=models.CASCADE,related_name='bookings')
    check_in = models.DateField(null=True,blank=True)
    check_out = models.DateField(null=True,blank=True)
    status = models.CharField( max_length=10,choices=STATUS_CHOICES,default='pending')
    created_date = models.DateTimeField(auto_now_add=True)











