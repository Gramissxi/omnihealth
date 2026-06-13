from config import NUM_USUARIOS, MEDICIONES_POR_USUARIO

from generadores.generador_usuarios import generar_usuario
from generadores.generador_mediciones import generar_medicion

from base_datos.mongo_cliente import obtener_base_mongo
from base_datos.cassandra_cliente import obtener_sesion_cassandra


# Mongo
db = obtener_base_mongo()
coleccion_usuarios = db["usuarios"]

# Cassandra
sesion = obtener_sesion_cassandra()
sesion.set_keyspace("omnihealth")


for numero_usuario in range(1, NUM_USUARIOS + 1):

    usuario = generar_usuario(numero_usuario)

    coleccion_usuarios.insert_one(usuario)

    id_usuario = usuario["id_usuario"]

    print(f"Usuario {id_usuario} insertado")

    for _ in range(MEDICIONES_POR_USUARIO):

        medicion = generar_medicion(id_usuario)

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

print("Proceso finalizado")