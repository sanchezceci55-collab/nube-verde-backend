from fastapi.testclient import TestClient
from app.main import app
import app.main as modulo_main
from firebase_admin import exceptions

client = TestClient(app)


def test_lecturas_sin_registros(monkeypatch):

    # Simular Firebase sin registros
    monkeypatch.setattr(
        modulo_main,
        "obtener_lecturas",
        lambda: None
    )

    response = client.get("/lecturas")

    assert response.status_code == 200

    assert response.json() == {
        "total": 0,
        "lecturas": []
    }

def test_lecturas_con_registros(monkeypatch):

    # Simular registros provenientes de Firebase
    datos_firebase = {
        "-Oabc123": {
            "id_dispositivo": "lab_a_clima_01",
            "id_ciclo": "ciclo_prueba_001",
            "zona": "Laboratorio_A",
            "tipo": "climatizacion",
            "cantidad_equipos": 1,
            "estado": "encendido",
            "potencia_estimada_w": 1000,
            "consumo_kwh": 0.25,
            "timestamp_inicio": "2026-12-05T10:00:00-06:00",
            "timestamp_fin": "2026-12-05T10:01:00-06:00"
        },
        "-Odef456": {
            "id_dispositivo": "lab_a_pc_grupo",
            "id_ciclo": "ciclo_prueba_001",
            "zona": "Laboratorio_A",
            "tipo": "computacion",
            "cantidad_equipos": 1,
            "estado": "encendido",
            "potencia_estimada_w": 500,
            "consumo_kwh": 0.15,
            "timestamp_inicio": "2026-12-05T10:00:00-06:00",
            "timestamp_fin": "2026-12-05T10:01:00-06:00"
        }
    }

    monkeypatch.setattr(
        modulo_main,
        "obtener_lecturas",
        lambda: datos_firebase
    )

    response = client.get("/lecturas")

    resultado = response.json()

    assert response.status_code == 200
    assert resultado["total"] == 2
    assert len(resultado["lecturas"]) == 2

    # Verificar que se conserven los identificadores de Firebase
    ids_firebase = [
        lectura["id_firebase"]
        for lectura in resultado["lecturas"]
    ]

    assert "-Oabc123" in ids_firebase
    assert "-Odef456" in ids_firebase


def test_lecturas_con_registro_invalido(monkeypatch):

    datos_firebase = {
        "-Oabc123": "registro_invalido"
    }

    monkeypatch.setattr(
        modulo_main,
        "obtener_lecturas",
        lambda: datos_firebase
    )

    response = client.get("/lecturas")

    resultado = response.json()

    assert response.status_code == 200
    assert resultado["total"] == 1
    assert resultado["lecturas"][0]["id_firebase"] == "-Oabc123"
    assert resultado["lecturas"][0]["valor_original"] == "registro_invalido"


def test_error_conexion_firebase(monkeypatch):

    # Simular un error de conexión con Firebase
    def simular_error():
        raise exceptions.FirebaseError(
            "unavailable",
            "Firebase no disponible"
        )

    monkeypatch.setattr(
        modulo_main,
        "obtener_lecturas",
        simular_error
    )

    response = client.get("/lecturas")

    assert response.status_code == 503

    assert response.json() == {
        "detail": "No fue posible consultar Firebase"
    }


def test_lecturas_con_campos_faltantes(monkeypatch):

    datos_firebase = {
        "-Oabc123": {
            "id_dispositivo": "lab_a_clima_01",
            "consumo_kwh": 0.25
        }
    }

    monkeypatch.setattr(
        modulo_main,
        "obtener_lecturas",
        lambda: datos_firebase
    )

    response = client.get("/lecturas")

    resultado = response.json()

    assert response.status_code == 200
    assert resultado["total"] == 1
    assert resultado["lecturas"][0]["id_firebase"] == "-Oabc123"
    assert resultado["lecturas"][0]["id_dispositivo"] == "lab_a_clima_01"
    assert resultado["lecturas"][0]["consumo_kwh"] == 0.25