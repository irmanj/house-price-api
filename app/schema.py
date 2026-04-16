from pydantic import BaseModel

class HouseRequest(BaseModel):
    luas: float
    kamar: int