from datetime import datetime, timedelta, timezone

from app.models.lectura import Lectura
from app.services.procesamiento import procesar_lecturas


def crear_lectura(
    id_ciclo="ciclo_001",
    id_dispositivo="lab_a_clima_01",
    consumo_kwh=0.25,
    potencia_estimada_w=500
):
    timestamp_inicio = datetime(
        2026, 12, 5, 10, 0, 0, tzinfo=timezone.utc
    )

    return Lectura(
        id_dispositivo=id_dispositivo,
        zona="laboratorio_a",
        tipo="climatizacion",
        id_ciclo=id_ciclo,
        cantidad_equipos=1,
        estado="encendido",
        potencia_estimada_w=potencia_estimada_w,
        consumo_kwh=consumo_kwh,
        timestamp_inicio=timestamp_inicio,
        timestamp_fin=timestamp_inicio + timedelta(minutes=1)
    )


def test_procesar_lecturas_sin_duplicados():
    lecturas = [
        crear_lectura(id_dispositivo="dispositivo_01"),
        crear_lectura(id_dispositivo="dispositivo_02")
    ]

    resultado = procesar_lecturas(lecturas)

    assert resultado["total_lecturas_recibidas"] == 2
    assert resultado["total_lecturas_procesadas"] == 2
    assert resultado["total_duplicados_descartados"] == 0


def test_procesar_duplicados_identicos():
    lectura = crear_lectura()

    resultado = procesar_lecturas([
        lectura,
        lectura
    ])

    assert resultado["total_lecturas_recibidas"] == 2
    assert resultado["total_lecturas_procesadas"] == 1
    assert resultado["total_duplicados_descartados"] == 1
    assert resultado["total_duplicados_conflictivos"] == 0

    assert resultado["resumen_zonas"]["laboratorio_a"][
        "consumo_total_kwh"
    ] == 0.25


def test_procesar_duplicados_conflictivos():
    lectura_original = crear_lectura(consumo_kwh=0.25)

    lectura_conflictiva = crear_lectura(consumo_kwh=0.40)

    resultado = procesar_lecturas([
        lectura_original,
        lectura_conflictiva
    ])

    assert resultado["total_lecturas_procesadas"] == 1
    assert resultado["total_duplicados_descartados"] == 1
    assert resultado["total_duplicados_conflictivos"] == 1

    assert resultado["resumen_zonas"]["laboratorio_a"][
        "consumo_total_kwh"
    ] == 0.25


def test_mismo_dispositivo_en_ciclos_diferentes():
    lectura_01 = crear_lectura(
        id_ciclo="ciclo_001"
    )

    lectura_02 = crear_lectura(
        id_ciclo="ciclo_002"
    )

    resultado = procesar_lecturas([
        lectura_01,
        lectura_02
    ])

    assert resultado["total_lecturas_recibidas"] == 2
    assert resultado["total_lecturas_procesadas"] == 2
    assert resultado["total_duplicados_descartados"] == 0


def test_procesar_lista_vacia():
    resultado = procesar_lecturas([])

    assert resultado["total_lecturas_recibidas"] == 0
    assert resultado["total_lecturas_procesadas"] == 0
    assert resultado["total_duplicados_descartados"] == 0
    assert resultado["total_duplicados_conflictivos"] == 0
    assert resultado["resumen_zonas"] == {}
    assert resultado["resumen_tipos"] == {}
    assert resultado["resumen_intervalos"] == {}