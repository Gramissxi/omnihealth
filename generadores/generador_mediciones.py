from datetime import datetime
import random

from config import PORCENTAJE_ANOMALIAS


def generar_medicion(id_usuario):

    es_anomalia = random.random() < PORCENTAJE_ANOMALIAS

    if es_anomalia:
        frecuencia_cardiaca = random.randint(121, 160)
        nivel_oxigeno = random.randint(80, 89)
        nivel_estres = random.randint(8, 10)
        alerta_generada = True
    else:
        frecuencia_cardiaca = random.randint(60, 100)
        nivel_oxigeno = random.randint(95, 100)
        nivel_estres = random.randint(1, 7)
        alerta_generada = False

    return {
        "id_usuario": id_usuario,
        "fecha": datetime.now().date(),
        "timestamp": datetime.now(),
        "frecuencia_cardiaca": frecuencia_cardiaca,
        "nivel_oxigeno": nivel_oxigeno,
        "nivel_estres": nivel_estres,
        "alerta_generada": alerta_generada
    }