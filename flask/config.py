import os, sys
from dotenv import load_dotenv

load_dotenv()

pythonpath = os.getenv("PYTHONPATH")
if pythonpath and pythonpath not in sys.path:
    sys.path.append(pythonpath)


FLASK_ENV = os.getenv("FLASK_ENV", "production")
FLASK_DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"
FLASK_HOST = os.getenv("FLASK_HOST", "0.0.0.0")
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", 5432))
POSTGRES_DB = os.getenv("POSTGRES_DB", "banking")
POSTGRES_USER = os.getenv("POSTGRES_USER", "banking")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "banking")

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
IMPORT_COMMAND_TOPIC = os.getenv("IMPORT_COMMAND_TOPIC", "import.commands")
IMPORT_DATA_TOPIC = os.getenv("IMPORT_DATA_TOPIC", "import.data")

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

SERVICE_NAME = os.getenv("SERVICE_NAME", "banking-importer")
