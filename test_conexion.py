from pymongo import MongoClient
from cassandra.cluster import Cluster

from config import MONGO_URI, CASSANDRA_HOST

print("Probando MongoDB...")

try:
    mongo_client = MongoClient(MONGO_URI)
    mongo_client.admin.command("ping")
    print("✅ MongoDB conectado correctamente")
except Exception as e:
    print("❌ Error MongoDB:", e)

print()

print("Probando Cassandra...")

try:
    cluster = Cluster([CASSANDRA_HOST])
    session = cluster.connect()
    print("✅ Cassandra conectado correctamente")
except Exception as e:
    print("❌ Error Cassandra:", e)