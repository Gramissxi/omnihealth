from datetime import datetime
from base_datos.cassandra_cliente import obtener_sesion_cassandra

sesion = obtener_sesion_cassandra()
sesion.set_keyspace("omnihealth")

registros = [
    ("2026-06-01 10:00:00", 125),
    ("2026-06-01 10:01:00", 130),
    ("2026-06-01 10:02:00", 128),
    ("2026-06-01 10:03:00", 135),
    ("2026-06-01 10:04:00", 140)
]

for fecha_hora, fc in registros:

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
        "U001",
        datetime.strptime("2026-06-01", "%Y-%m-%d").date(),
        datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M:%S"),
        fc,
        98,
        9,
        True
    ))

print("Patrón 1 cargado correctamente")