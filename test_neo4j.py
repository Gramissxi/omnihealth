from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "Omnihealth2026!")
)

with driver.session(database="omnihealth") as session:

    resultado = session.run("""
    RETURN 1 AS valor
    """)

    print(resultado.single()["valor"])