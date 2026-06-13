from base_datos.cassandra_cliente import obtener_sesion_cassandra
from base_datos.neo4j_cliente import obtener_driver

# Cassandra
sesion_cassandra = obtener_sesion_cassandra()
sesion_cassandra.set_keyspace("omnihealth")

# Neo4j
driver = obtener_driver()

# Buscar registros anómalos reales
resultado = sesion_cassandra.execute("""
SELECT *
FROM mediciones_fisiologicas
WHERE alerta_generada = true
ALLOW FILTERING
""")

with driver.session(database="omnihealth") as session:

    contador = 1

    for fila in resultado:

        # Clasificación del riesgo
        if fila.nivel_oxigeno < 90:
            tipo_riesgo = "Oxigeno_Bajo"

        elif fila.frecuencia_cardiaca > 120:
            tipo_riesgo = "Taquicardia"

        elif fila.nivel_estres >= 8:
            tipo_riesgo = "Estres_Alto"

        else:
            continue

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
        id_usuario=fila.id_usuario,
        id_evento=f"ER{contador}",
        tipo=tipo_riesgo
        )

        contador += 1

print("Eventos de riesgo cargados en Neo4j")