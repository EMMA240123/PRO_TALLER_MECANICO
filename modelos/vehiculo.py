from sqlalchemy import Column, Integer, String, ForeignKey
from config.database import Base

class Vehiculo(Base):

    __tablename__ = "vehiculos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String)
    modelo = Column(String)
    placas = Column(String)

    cliente_id = Column(Integer, ForeignKey("clientes.id"))
