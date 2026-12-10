from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from src.core.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    usuario = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    rol = Column(String, default="user")

    tableros = relationship("Tablero", back_populates="usuario")

class Tablero(Base):
    __tablename__ = "tableros"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    total_tareas = Column(Integer, default=0)

    usuario = relationship("Usuario", back_populates="tableros")
    tareas = relationship("Tarea", back_populates="tablero", cascade="all, delete-orphan")

class Tarea(Base):
    __tablename__ = "tareas"
    id = Column(Integer, primary_key=True, index=True)
    tablero_id = Column(Integer, ForeignKey("tableros.id"), nullable=False)
    titulo = Column(String, nullable=False)
    estado = Column(String, default="pendiente")
    prioridad = Column(String, default="media")
    fecha_limite = Column(Date, nullable=True)

    tablero = relationship("Tablero", back_populates="tareas")