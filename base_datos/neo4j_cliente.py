from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "Omnihealth2026!")
)

def obtener_driver():
    return driver