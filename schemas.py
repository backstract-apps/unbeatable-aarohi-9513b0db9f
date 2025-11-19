from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Appointments(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: Optional[Any]=None


class ReadAppointments(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: Optional[Any]=None
    class Config:
        from_attributes = True


class Doctors(BaseModel):
    name: Optional[str]=None
    specialization: Optional[str]=None


class ReadDoctors(BaseModel):
    name: Optional[str]=None
    specialization: Optional[str]=None
    class Config:
        from_attributes = True


class Patients(BaseModel):
    name: str
    age: Optional[int]=None
    gender: Optional[Any]=None


class ReadPatients(BaseModel):
    name: str
    age: Optional[int]=None
    gender: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    pass


class ReadUsers(BaseModel):
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class PostUsersQueryParams(BaseModel):
    """Query parameter validation for post_users"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
