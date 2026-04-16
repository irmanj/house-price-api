from pydantic import BaseModel

class HouseRequest(BaseModel):
    luas: Float
    kamar: int