# schemas.py

from pydantic import BaseModel
from typing import Optional

# --- Esquema para el destino ---
class DestinoBase(BaseModel):
    nombre: str  # Nombre del destino
    distancia: float  # Distancia en kilómetros
    tiempo: int  # Tiempo estimado en minutos

# Esquema para la salida del destino con el campo 'id' generado por la DB
class DestinoOut(DestinoBase):
    id: int
    class Config:
        orm_mode = True  # Permite que los objetos de SQLAlchemy se conviertan en modelos Pydantic

# --- Esquema para el vehículo ---
class VehiculoBase(BaseModel):
    placa: str  # Placa del vehículo
    modelo: str  # Modelo del vehículo
    capacidad: int  # Capacidad de pasajeros
    activo: bool = True  # Si está en servicio
    destino_id: Optional[int]  # Id del destino relacionado (opcional al crear el vehículo)

# Esquema para la salida del vehículo, incluye 'id' y 'origen'
class VehiculoOut(VehiculoBase):
    id: int
    origen: str  # Siempre será 'Bogotá'
    class Config:
        orm_mode = True  # Convertir objetos SQLAlchemy en objetos Pydantic
