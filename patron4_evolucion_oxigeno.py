from datetime import datetime, timedelta
from base_datos.cassandra_cliente import obtener_sesion_cassandra

sesion = obtener_sesion_cassandra()
sesion.set_keyspace("omnihealth")

id_usuario = "U002"

fecha_inicio = datetime.strptime("2026-06-01", "%Y-%m-%d").date()
fecha_fin = datetime.strptime("2026-06-07", "%Y-%m-%d").date()

fecha_actual = fecha_inicio

print("Evolución histórica del oxígeno")
print("--------------------------------")

while fecha_actual <= fecha_fin:

    resultado = sesion.execute("""
    SELECT timestamp, nivel_oxigeno
    FROM mediciones_fisiologicas
    WHERE id_usuario = %s
    AND fecha = %s
    """, (
        id_usuario,
        fecha_actual
    ))

    for fila in resultado:
        print(f"{fecha_actual} -> {fila.nivel_oxigeno}%")

    fecha_actual += timedelta(days=1)