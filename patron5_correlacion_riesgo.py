from base_datos.cassandra_cliente import obtener_sesion_cassandra
from base_datos.mongo_cliente import obtener_base_mongo
from base_datos.neo4j_cliente import obtener_driver

id_evento="ER001"
# Cassandra
sesion = obtener_sesion_cassandra()
sesion.set_keyspace("omnihealth")

# MongoDB
db = obtener_base_mongo()
coleccion_usuarios = db["usuarios"]

id_usuario = "U067"

# Obtener síntomas desde MongoDB
usuario = coleccion_usuarios.find_one({
    "id_usuario": id_usuario
})

sintomas = [
    s["descripcion"].lower()
    for s in usuario["sintomas_historico"]
]
print(f"Síntoma recuperado desde MongoDB: {sintomas}")

# Obtener mediciones desde Cassandra
resultado = sesion.execute("""
SELECT frecuencia_cardiaca, nivel_estres
FROM mediciones_fisiologicas
WHERE id_usuario = 'U067'
AND fecha = '2026-06-12'
""")

alerta_generada = False

for fila in resultado:

    print(
        f"FC: {fila.frecuencia_cardiaca} | "
        f"Estrés: {fila.nivel_estres}"
    )

    if (
        fila.frecuencia_cardiaca > 120
        and fila.nivel_estres >= 8
        and any(
            s in ["mareo", "fatiga", "dolor de pecho"]
            for s in sintomas
        )
    ):

        alerta_generada = True

        print("ALERTA: Patrón de riesgo detectado")

if alerta_generada:

    print("Resultado final: ALERTA GENERADA")

    driver = obtener_driver()

    with driver.session(database="omnihealth") as session:

        session.run("""
        MERGE (u:Usuario {
            id_usuario: $id_usuario
        })

        MERGE (e:EventoRiesgo {
            id_evento: $id_evento,
            tipo: $tipo
        })

        MERGE (u)-[:REGISTRA]->(e)
        """,
        id_usuario=id_usuario,
        id_evento="ER001",
        tipo="Taquicardia"
        )

    print("Evento registrado en Neo4j")

else:
    print("Resultado final: Sin anomalías")