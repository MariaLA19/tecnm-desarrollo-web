from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from src.core.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True)
    usuario = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    rol = Column(String, default="user")

class Tablero(Base):
    __tablename__ = "tableros"
    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(String, default="")
    owner = Column(String, default="")
    tareas = relationship("Tarea", back_populates="tablero", cascade="all, delete-orphan")

class Tarea(Base):
    __tablename__ = "tareas"
    id = Column(Integer, primary_key=True)
    tablero_id = Column(Integer, ForeignKey("tableros.id"), nullable=False)
    titulo = Column(String, nullable=False)
    estado = Column(String, default="pendiente")
    prioridad = Column(String, default="media")
    fecha_limite = Column(Date, nullable=True)
    owner = Column(String, default="")
    tablero = relationship("Tablero", back_populates="tareas")
