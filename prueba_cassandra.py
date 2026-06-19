from generadores.generador_mediciones import generar_medicion
from base_datos.cassandra_cliente import obtener_sesion_cassandra

sesion = obtener_sesion_cassandra()

sesion.set_keyspace("omnihealth")

medicion = generar_medicion("U001")

print(medicion)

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
VALUES (%s, %s, %s, %s, %s, %s, %s)
""", (
    medicion["id_usuario"],
    medicion["fecha"],
    medicion["timestamp"],
    medicion["frecuencia_cardiaca"],
    medicion["nivel_oxigeno"],
    medicion["nivel_estres"],
    medicion["alerta_generada"]
))

print(" Medición insertada en Cassandra")
#pruebas individuales de insercion