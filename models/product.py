from dataclasses import dataclass
from pydantic import BaseModel

# @dataclass //if we use basemodel then no need to write @dataclass
class Product(BaseModel):
    id: int
    name: str
    description: str
    price:float
    
    # def __init__(self, id: int, name: str, description: str, price: float): # Constructor to initialize a Product instance write @dataclass before define a model to skip this.
    #  self.id = id
    #  self.name = name
    #  self.description = description
    #  self.price = price





