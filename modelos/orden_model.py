from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base

class OrdenTrabajo(Base):
    __tablename__ = "orden_trabajo"

    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(Text, nullable=False)
    fecha = Column(Date)
    estado = Column(String(30), default="Pendiente")
    vehiculo_id = Column(Integer, ForeignKey("vehiculo.id"), nullable=False)

    vehiculo = relationship("Vehiculo")

