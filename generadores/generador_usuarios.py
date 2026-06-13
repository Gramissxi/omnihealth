from faker import Faker
import random

fake = Faker("es_ES")

ANTECEDENTES = [
    "Hipertension",
    "Diabetes",
    "Sedentarismo",
    "Obesidad",
    "Ninguno"
]

SINTOMAS = [
    "fatiga",
    "mareo",
    "ansiedad",
    "dolor de pecho",
    "dificultad respiratoria"
]


def generar_usuario(numero_usuario):

    return {
        "id_usuario": f"U{numero_usuario:03}",
        "datos_demograficos": {
            "nombre": fake.name(),
            "edad": random.randint(18, 80),
            "genero": random.choice(["F", "M"])
        },
        "antecedentes_clinicos": [
            {
                "condicion": random.choice(ANTECEDENTES)
            }
        ],
        "sintomas_historico": [
            {
                "fecha": "2026-06-01",
                "descripcion": random.choice(SINTOMAS),
                "intensidad": random.randint(1, 10),
                "observaciones": fake.sentence()
            }
        ]
    }