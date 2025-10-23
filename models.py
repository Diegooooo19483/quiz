# models.py

from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

# Base para crear modelos y la conexión a la base de datos
Base = declarative_base()
engine = create_engine("sqlite:///transportes.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

# --- Clase de destino (para las rutas de los buses) ---
class Destino(Base):
    __tablename__ = "destinos"
    
    # Definimos los campos de la tabla 'destinos'
    id = Column(Integer, primary_key=True)
    nombre = Column(String, unique=True)  # Nombre del destino (e.g., Medellín)
    distancia = Column(Float)  # Distancia al destino en kilómetros
    tiempo = Column(Integer)  # Tiempo estimado de viaje en minutos

    # Relación con la clase Vehiculo (1 destino puede tener varios vehículos)
    vehiculos = relationship("Vehiculo", back_populates="destino")

# --- Clase de vehículo (cada bus que va a un destino) ---
class Vehiculo(Base):
    __tablename__ = "vehiculos"
    
    # Definimos los campos de la tabla 'vehiculos'
    id = Column(Integer, primary_key=True)
    placa = Column(String, unique=True)  # Placa del vehículo
    modelo = Column(String)  # Modelo del vehículo (e.g., Mercedes)
    capacidad = Column(Integer)  # Número de personas que puede transportar
    activo = Column(Boolean, default=True)  # Si el vehículo está en servicio
    origen = Column(String, default="Bogotá")  # Todos los buses salen de Bogotá

    # Relación con Destino (un vehículo tiene un destino)
    destino_id = Column(Integer, ForeignKey("destinos.id"))
    destino = relationship("Destino", back_populates="vehiculos")

# --- Función para obtener sesión de DB ---
def get_db():
    db = SessionLocal()
    try:
        yield db  # Devuelve la sesión abierta
    finally:
        db.close()  # Cierra la sesión al terminar
