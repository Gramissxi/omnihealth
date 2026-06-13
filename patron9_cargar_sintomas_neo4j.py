from base_datos.mongo_cliente import obtener_base_mongo
from base_datos.neo4j_cliente import obtener_driver

db = obtener_base_mongo()
usuarios = db["usuarios"]

driver = obtener_driver()

usuarios_fatiga = usuarios.find(
    {"sintomas_historico.descripcion": "fatiga"}
)

with driver.session(database="omnihealth") as session:

    for usuario in usuarios_fatiga:

        id_usuario = usuario["id_usuario"]

        session.run("""
        MERGE (u:Usuario {
            id_usuario: $id_usuario
        })

        MERGE (s:Sintoma {
            nombre: 'fatiga'
        })

        MERGE (u)-[:PADECE_DE]->(s)
        """,
        id_usuario=id_usuario
        )

print("Usuarios con fatiga cargados en Neo4j")