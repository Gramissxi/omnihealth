from cassandra.cluster import Cluster
from config import CASSANDRA_HOST


def obtener_sesion_cassandra():
    cluster = Cluster([CASSANDRA_HOST])
    return cluster.connect()