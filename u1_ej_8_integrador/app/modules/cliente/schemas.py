from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class ClienteBase(BaseModel):
    nombre: str = Field(...,min_length=3, max_length=50, example="Giuliana")
    apellido: str = Field(..., min_length=3, max_length=50, example="Fragapane")
    edad: Optional[int] = Field(None, ge=18, le=100, example=30)
    email: EmailStr = Field(..., example="giuliana@example.com")

class ClienteCreate(ClienteBase):
    pass  # Exige todos los campos obligatorios de Base

class ClienteUpdate(BaseModel):
    # Opcional: Se usa si en el futuro se implementa PATCH (actualización parcial)
    nombre: Optional[str] = Field(None, min_length=3, max_length=50, example="Giuliana")
    apellido: Optional[str] = Field(None, min_length=3, max_length=50, example="Fragapane")
    edad: Optional[int] = Field(None, ge=18, le=100, example=30)
    email: Optional[EmailStr] = Field(None, example="giuliana@example.com")
    activo: Optional[bool] = None  # Permite activar/desactivar al actualizar

# ClienteRead hereda de ClienteBase y agrega el campo ID, que es parte del contrato de salida 
# (response_model) para los endpoints que devuelven datos de clientes.
class ClienteRead(ClienteBase):
    id: int  # Contrato de salida: siempre incluye el ID generado
    activo: bool # Estado actual del cliente (activo o desactivado)
