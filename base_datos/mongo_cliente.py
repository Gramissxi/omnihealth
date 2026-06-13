from pymongo import MongoClient
from config import MONGO_URI


def obtener_base_mongo():
    cliente = MongoClient(MONGO_URI)
    return cliente["omnihealth"]