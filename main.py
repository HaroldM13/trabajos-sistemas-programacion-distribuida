from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio
from redis_client import r
from producer import enviar_evento
from db import cursor, conn

app = FastAPI()

class Cita(BaseModel):
    horario: str

# Crear cita
@app.post("/crear_cita")
async def crear_cita(cita: Cita):
    key = f"Cita:{cita.horario}"

    lock = r.set(key, "ocupado", nx=True)

    if not lock:
        raise HTTPException(status_code=400, detail="Horario ocupado")

    # Guardar en base de datos
    cursor.execute(
        "INSERT INTO citas (horario, estado) VALUES (%s, %s)",
        (cita.horario, "reservada")
    )
    conn.commit()

    enviar_evento(f"Cita creada {cita.horario}")

    await asyncio.sleep(1)

    return {"mensaje": "Cita creada correctamente"}


@app.delete("/cancelar_cita")
async def cancelar_cita(cita: Cita):
    horario = cita.horario.strip()
    key = f"Cita:{horario}"

    if not r.exists(key):
        raise HTTPException(status_code=404, detail="No existe la cita")

    r.delete(key)

    cursor.execute(
        "DELETE FROM citas WHERE horario=%s",
        (horario,)
    )
    conn.commit()

    enviar_evento(f"Cita cancelada {horario}")

    await asyncio.sleep(1)

    return {"mensaje": "Cita cancelada correctamente"}