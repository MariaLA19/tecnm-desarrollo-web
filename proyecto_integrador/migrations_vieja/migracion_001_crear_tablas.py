"""Hito 3 - Migración 001: crear tablas usuarios, tableros, tareas.

Para aplicar: python migrations/migracion_001_crear_tablas.py
Para revertir: python migrations/migracion_001_crear_tablas.py down
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.database import Base, engine
from src.models import entidades  # noqa: F401 - registra los modelos

def upgrade():
    print("Aplicando migración 001: creando tablas...")
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas: usuarios, tableros, tareas")

def downgrade():
    print("Revirtiendo migración 001: borrando tablas...")
    Base.metadata.drop_all(bind=engine)
    print("Tablas borradas")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "down":
        downgrade()
    else:
        upgrade()