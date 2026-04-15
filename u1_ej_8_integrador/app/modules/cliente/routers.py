from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List, Optional
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])

# ---------------------------------------------------------
# ALTA DE CLIENTE
# Método: POST | Endpoint: /clientes | Estado: 201 Created
# ---------------------------------------------------------
@router.post(
    "/", response_model=schemas.ClienteRead, status_code=status.HTTP_201_CREATED
)
async def crear_cliente(cliente: schemas.ClienteCreate):
    return await services.crear_cliente(cliente)

# ---------------------------------------------------------
# LISTAR CLIENTES
# Método: GET | Endpoint: /clientes | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/", response_model=List[schemas.ClienteRead], status_code=status.HTTP_200_OK
)
async def listar_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=50),
    nombre: Optional[str] = Query(None),
    activo: Optional[bool] = Query(None)):
    return await services.obtener_clientes(skip, limit, nombre, activo)

# ---------------------------------------------------------
# DETALLE DE X CLIENTE
# Método: GET | Endpoint: /clientes/{id} | Estado: 200 OK
# --------------------------------------------------------
@router.get(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
async def detalle_cliente(id: int = Path(..., ge=1)):
    cliente = await services.obtener_cliente_por_id(id)
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return cliente

# ---------------------------------------------------------
# ACTUALIZACIÓN (Reemplazo Total)
# Método: PUT | Endpoint: /clientes/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
async def actualizar_cliente(cliente: schemas.ClienteCreate, id: int = Path(..., ge=1)):
    # Usamos ClienteCreate porque es un reemplazo total (exige todos los campos)
    updated = await services.actualizar_cliente(id, cliente)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return updated

# ---------------------------------------------------------
# BORRADO LÓGICO
# Método: PUT | Endpoint: /clientes/{id}/desactivar | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}/desactivar", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
async def desactivar_cliente(id: int = Path(..., ge=1)):
    deactivated = await services.desactivar_cliente(id)
    if not deactivated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return deactivated