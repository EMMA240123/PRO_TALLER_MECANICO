from pydantic import BaseModel

class ClienteVehiculo(BaseModel):
    nombre: str
    telefono: str
    marca: str
    modelo: str
    placas: str
