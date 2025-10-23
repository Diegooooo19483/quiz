# main.py

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from models import Destino, Vehiculo, get_db
from schemas import DestinoBase, DestinoOut, VehiculoBase, VehiculoOut

# Crear una instancia de FastAPI
app = FastAPI()

# --- Endpoints de Destinos ---
@app.post("/destinos/", response_model=DestinoOut)
def crear_destino(destino: DestinoBase, db: Session = Depends(get_db)):
    # Verificamos si el destino ya existe
    if db.query(Destino).filter(Destino.nombre == destino.nombre).first():
        raise HTTPException(status_code=400, detail="Destino ya existe")
    
    # Si no existe, lo creamos
    nuevo_destino = Destino(**destino.dict())
    db.add(nuevo_destino)
    db.commit()
    db.refresh(nuevo_destino)
    return nuevo_destino

@app.get("/destinos/", response_model=List[DestinoOut])
def listar_destinos(db: Session = Depends(get_db)):
    # Obtenemos todos los destinos
    return db.query(Destino).all()

# --- Endpoints de Vehículos ---
@app.post("/vehiculos/", response_model=VehiculoOut)
def crear_vehiculo(vehiculo: VehiculoBase, db: Session = Depends(get_db)):
    # Creamos el vehículo
    nuevo_vehiculo = Vehiculo(**vehiculo.dict())
    db.add(nuevo_vehiculo)
    db.commit()
    db.refresh(nuevo_vehiculo)
    return nuevo_vehiculo

@app.get("/vehiculos/", response_model=List[VehiculoOut])
def listar_vehiculos(db: Session = Depends(get_db)):
    # Obtenemos todos los vehículos
    return db.query(Vehiculo).all()

@app.put("/vehiculos/{id}", response_model=VehiculoOut)
def actualizar_vehiculo(id: int, vehiculo: VehiculoBase, db: Session = Depends(get_db)):
    # Actualizamos los datos del vehículo
    veh = db.query(Vehiculo).filter(Vehiculo.id == id).first()
    if not veh:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    
    for key, value in vehiculo.dict(exclude_unset=True).items():
        setattr(veh, key, value)
    
    db.commit()
    db.refresh(veh)
    return veh

@app.delete("/vehiculos/{id}")
def eliminar_vehiculo(id: int, db: Session = Depends(get_db)):
    # Eliminamos el vehículo
    veh = db.query(Vehiculo).filter(Vehiculo.id == id).first()
    if not veh:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    
    db.delete(veh)
    db.commit()
    return {"ok": True}
