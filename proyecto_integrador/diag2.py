from src.core.database import Base
from src.models import entidades
import sqlite3
print("MODELOS:", [c.name for c in Base.metadata.tables['tableros'].columns])
con = sqlite3.connect('proyecto.db')
print("BASE REAL:", con.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='tableros'").fetchall())