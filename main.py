from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from config.database import engine, SessionLocal, Base
import modelos

app = FastAPI(
    title="API Taller Mecánico",
    description="Sistema para administrar clientes, vehículos y órdenes de servicio",
    version="1.0"
)

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"mensaje": "API del Taller Mecánico funcionando correctamente"}


@app.post("/api/v1/taller/registrar-cliente-vehiculo", tags=["Taller"])
def registrar_cliente_vehiculo(
    nombre: str = Query(..., description="Nombre del cliente"),
    telefono: str = Query(..., description="Teléfono del cliente"),
    marca: str = Query(..., description="Marca del vehículo"),
    modelo: str = Query(..., description="Modelo del vehículo"),
    placas: str = Query(..., description="Placas del vehículo"),
    db: Session = Depends(get_db)
):

    nuevo_cliente = modelos.Cliente(
        nombre=nombre,
        telefono=telefono
    )

    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)

    nuevo_vehiculo = modelos.Vehiculo(
        marca=marca,
        modelo=modelo,
        placas=placas,
        cliente_id=nuevo_cliente.id
    )

    db.add(nuevo_vehiculo)
    db.commit()

    return {"mensaje": "Cliente y vehículo registrados correctamente"}
