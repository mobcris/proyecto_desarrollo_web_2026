from fastapi import FastAPI, Response, status # type: ignore
from pydantic import BaseModel # type: ignore

app = FastAPI()

# Diccionario con las mascotas
mis_mascotas = {
    1: {'nombre': 'baly', 'raza': 'perro'},
    2: {'nombre': 'yeto', 'raza': 'lobo'},
    3: {'nombre': 'ludo', 'raza': 'loro'}
}

@app.get("/")
def read_root():
    return {"mensaje": "El código funciona"}

@app.get("/mascotas/{id}")
def detalle_mascota(id: int, response: Response):
    mascota = mis_mascotas.get(id, None)
    print(mascota)
    if not mascota:
        response.status_code = status.HTTP_404_NOT_FOUND
        mascota = {"error": "Mascota no encontrada"}
    return mascota

# Modelo para validar datos de nuevas mascotas
class Mascota(BaseModel):
    id: int
    nombre: str
    raza: str

# Ruta POST para agregar nuevas mascotas
@app.post("/mascotas/")
def agregar_mascota(mascota: Mascota):
    if mascota.id in mis_mascotas:
        return {"error": "Ya existe una mascota con ese ID"}
    mis_mascotas[mascota.id] = {"nombre": mascota.nombre, "raza": mascota.raza}
    return {"mensaje": "Mascota agregada correctamente", "mascota": mis_mascotas[mascota.id]}
