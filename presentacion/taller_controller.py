from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from modelos.cliente import Cliente
from modelos.vehiculo import Vehiculo

router = APIRouter(
    prefix="/api/v1/taller",
    tags=["Taller"]
)

@router.post("/registrar-cliente-vehiculo")
def registrar_cliente_vehiculo(
    nombre: str,
    telefono: str,
    marca: str,
    modelo: str,
    placas: str,
    db: Session = Depends(get_db)
):

    nuevo_cliente = Cliente(
        nombre=nombre,
        telefono=telefono
    )

    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)

    nuevo_vehiculo = Vehiculo(
        marca=marca,
        modelo=modelo,
        placas=placas,
        cliente_id=nuevo_cliente.id
    )

    db.add(nuevo_vehiculo)
    db.commit()

    return {
        "mensaje": "Cliente y vehículo registrados correctamente"
    }
