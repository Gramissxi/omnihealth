from datetime import datetime
from base_datos.cassandra_cliente import obtener_sesion_cassandra

sesion = obtener_sesion_cassandra()
sesion.set_keyspace("omnihealth")

datos = [
    ("2026-06-01", 98),
    ("2026-06-02", 97),
    ("2026-06-03", 96),
    ("2026-06-04", 95),
    ("2026-06-05", 94),
    ("2026-06-06", 93),
    ("2026-06-07", 92)
]

for fecha, oxigeno in datos:

    sesion.execute("""
    INSERT INTO mediciones_fisiologicas (
        id_usuario,
        fecha,
        timestamp,
        frecuencia_cardiaca,
        nivel_oxigeno,
        nivel_estres,
        alerta_generada
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """, (
        "U002",
        datetime.strptime(fecha, "%Y-%m-%d").date(),
        datetime.strptime(fecha + " 10:00:00", "%Y-%m-%d %H:%M:%S"),
        80,
        oxigeno,
        4,
        False
    ))

print("Datos históricos cargados")