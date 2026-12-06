import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django
django.setup()
from django.db import connections
conexion = connections["default"]
conexion.ensure_connection()
print("Django conectado:", conexion.settings_dict["ENGINE"], conexion.settings_dict["NAME"])
print("Ping MongoDB:", conexion.database.client.admin.command("ping")["ok"])
