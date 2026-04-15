from typing import List, Optional
from .schemas import ClienteCreate, ClienteRead

# Simulamos que la BD guarda objetos tipo ClienteRead (con ID asignado)
db_clientes: List[ClienteRead] = [] # Nuestra "base de datos" en memoria
id_counter = 1 # Contador para asignar IDs únicos a cada cliente creado


#---------------------------------------------------------
# ALTA DE CLIENTE
#---------------------------------------------------------
async def crear_cliente(data: ClienteCreate) -> ClienteRead:
    global id_counter
    nuevo = ClienteRead(id=id_counter, activo=True, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo

#---------------------------------------------------------
# LISTAR CLIENTES
#---------------------------------------------------------
async def obtener_clientes(skip: int, limit: int, nombre = None, activo = None) -> List[ClienteRead]:
    resultados = db_clientes
    if nombre:
        resultados = [c for c in resultados if nombre.lower() in c.nombre.lower()]
    if activo is not None:
        resultados = [c for c in resultados if c.activo == activo]
    return resultados[skip : skip + limit]

#---------------------------------------------------------
# DETALLE DE X CLIENTE
#---------------------------------------------------------
async def obtener_cliente_por_id(id: int) -> Optional[ClienteRead]:
    for c in db_clientes:
        if c.id == id:
            return c
    return None

#---------------------------------------------------------
# ACTUALIZACIÓN (Reemplazo Total)
#---------------------------------------------------------
async def actualizar_cliente(id: int, data: ClienteCreate) -> Optional[ClienteRead]:
    # Reemplazo total: Requiere todos los campos validables (ClienteCreate)
    for index, c in enumerate(db_clientes): # Iteramos con enumerate para obtener el índice y poder actualizar la lista
        if c.id == id:
            cliente_actualizado = ClienteRead(id=id, activo=c.activo, **data.model_dump())
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None

#---------------------------------------------------------
# BORRADO LÓGICO
#---------------------------------------------------------
async def desactivar_cliente(id: int) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            cliente_desactivado = ClienteRead(**c_dict)
            db_clientes[index] = cliente_desactivado
            return cliente_desactivado
    return None

