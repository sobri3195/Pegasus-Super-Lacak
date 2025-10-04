import os

APP_NAME = "Pegasus-Super-Lacak"
APP_VERSION = "1.1.0"  # versi modular
DEFAULT_API_KEY = os.getenv("PEGASUS_API_KEY", "pegasus")
ALLOW_EMPTY_API_KEY = True
DEFAULT_HOST = os.getenv("HOST", "127.0.0.1")
DEFAULT_PORT = int(os.getenv("PORT", "8000"))
