from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# “Base de datos” en memoria
alumnos: Dict[str, float] = {}

# Modelo para crear / actualizar nota
class Nota(BaseModel):
    nombre: str
    nota: float

@app.get("/")
def home():
    return {"mensaje": "API de Alumnos y Notas"}

@app.get("/nota/{nombre}")
def obtener_nota(nombre: str):
    nombre = nombre.lower()
    if nombre in alumnos:
        return {"nombre": nombre, "nota": alumnos[nombre]}
    raise HTTPException(status_code=404, detail="Alumno no encontrado")

@app.post("/nota/")
def asignar_nota(n: Nota):
    nombre = n.nombre.lower()
    alumnos[nombre] = n.nota
    return {"mensaje": "Nota asignada", "nombre": nombre, "nota": n.nota}

@app.get("/alumnos")
def listar_alumnos():
    return alumnos
