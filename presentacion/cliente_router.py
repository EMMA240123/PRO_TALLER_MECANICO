from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from base_datos.connection import SessionLocal
from servicios.cliente_schema import ClienteCreate, ClienteResponse
from logica_negocio import cliente_service

router = APIRouter(prefix="/clientes", tags=["Clientes"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ClienteResponse)
def crear(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return cliente_service.crear_cliente(db, cliente)

@router.get("/", response_model=list[ClienteResponse])
def listar(db: Session = Depends(get_db)):
    return cliente_service.listar_clientes(db)

@router.get("/{cliente_id}", response_model=ClienteResponse)
def obtener(cliente_id: int, db: Session = Depends(get_db)):
    return cliente_service.buscar_cliente(db, cliente_id)

@router.delete("/{cliente_id}")
def eliminar(cliente_id: int, db: Session = Depends(get_db)):
    return cliente_service.eliminar_cliente(db, cliente_id)
