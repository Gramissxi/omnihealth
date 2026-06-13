from base_datos.cassandra_cliente import obtener_sesion_cassandra

sesion = obtener_sesion_cassandra()
sesion.set_keyspace("omnihealth")

resultado = sesion.execute("""
SELECT timestamp, nivel_oxigeno
FROM mediciones_fisiologicas
WHERE id_usuario = 'U067'
AND fecha = '2026-06-12'
""")

alerta_generada = False

for fila in resultado:

    print(
        f"Timestamp: {fila.timestamp} | "
        f"Oxígeno: {fila.nivel_oxigeno}"
    )

    if fila.nivel_oxigeno < 90:

        alerta_generada = True

        print(
            f"ALERTA: Oxígeno bajo detectado "
            f"({fila.nivel_oxigeno}%)"
        )

if alerta_generada:
    print("Resultado final: ALERTA GENERADA")
else:
    print("Resultado final: Sin anomalías")