
from pydantic import BaseModel
from typing import Optional


class MobileResponse(BaseModel):

    id: int
    brand: str
    model: str
    price: float
    ram: Optional[str] = None
    storage: Optional[str] = None
    battery: Optional[str] = None
    image_url: Optional[str] = None


class MobileUpdate(BaseModel):

    brand: Optional[str] = None
    model: Optional[str] = None
    price: Optional[float] = None
    ram: Optional[str] = None
    storage: Optional[str] = None
    battery: Optional[str] = None
