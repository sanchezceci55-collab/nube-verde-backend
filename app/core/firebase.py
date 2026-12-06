
import os
from pathlib import Path

import firebase_admin
from firebase_admin import credentials, db
from dotenv import load_dotenv


# Ruta raíz del proyecto
BASE_DIR = Path(__file__).resolve().parents[2]


def obtener_configuracion():
    """Carga y valida la configuración de Firebase."""

    load_dotenv(BASE_DIR / ".env")

    database_url = os.getenv("FIREBASE_DATABASE_URL")
    credentials_path = os.getenv("FIREBASE_CREDENTIALS")

    if not database_url:
        raise ValueError("No se configuró FIREBASE_DATABASE_URL")

    if not credentials_path:
        raise ValueError("No se configuró FIREBASE_CREDENTIALS")

    credentials_file = (BASE_DIR / credentials_path).resolve()

    if not credentials_file.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo de credenciales: {credentials_file}"
        )

    return database_url, credentials_file


def obtener_app_firebase():
    """Obtiene la aplicación existente o inicializa Firebase."""

    try:
        return firebase_admin.get_app()

    except ValueError:
        database_url, credentials_file = obtener_configuracion()

        firebase_credential = credentials.Certificate(
            str(credentials_file)
        )

        return firebase_admin.initialize_app(
            firebase_credential,
            {
                "databaseURL": database_url
            }
        )


def obtener_lecturas():
    """
    Recupera los registros almacenados en Firebase Realtime Database.
    """

    app = obtener_app_firebase()

    lecturas_ref = db.reference(
        "lecturas",
        app=app
    )

    return lecturas_ref.get()
