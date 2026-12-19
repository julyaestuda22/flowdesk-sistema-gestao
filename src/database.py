from pathlib import Path
import sqlite3

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = PROJECT_ROOT / "data" / "flowdesk.db"
SCHEMA_FILE = PROJECT_ROOT / "schema.sql"


def connect(db_path=DEFAULT_DB):
    """Abre uma conexão SQLite e garante que a tabela exista."""
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    schema = SCHEMA_FILE.read_text(encoding="utf-8")
    connection.executescript(schema)
    return connection
