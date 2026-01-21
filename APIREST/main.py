from fastapi import FastAPI 
from typing  import List, Optional
from uuid import UUID, uuid4
from userModel import Genero, Role, Usuario

app = FastAPI()
db: List[Usuario]=[
    Usuario(
        id=uuid4(),
        nombre="Daniela",
        apellidos="Leon Jimenez",
        genero=Genero.femenino,
        roles=[Role.admin],
    ),
    Usuario(
        id=uuid4(),
        nombre="Carlitos",
        apellidos="Cabrera Fosado",
        genero=Genero.masculino,
        roles=[Role.admin],
    ),
    Usuario(
        id=uuid4(),
        nombre="Tania",
        apellidos="Marquez Cabrera",
        genero=Genero.femenino,
        roles=[Role.admin],
    ),
    Usuario(
        id=uuid4(),
        nombre="Abril",
        apellidos="Guzman Pazos",
        genero=Genero.masculino,
        roles=[Role.invitado],
    ),
]

@app.get("/")
async def root():
    return {"saludo":"Hola 8B IDGS hijos de tio randolfin"}

@app.get("/api/v1/users")
async def get_users():
    return db