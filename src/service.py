from src.database import connect

VALID_PRIORITIES = {"Baixa", "Média", "Alta"}
VALID_STATUSES = {"Aberta", "Em andamento", "Concluída", "Cancelada"}


def create_request(title, description, requester, priority="Média", db_path=None):
    title = title.strip()
    description = description.strip()
    requester = requester.strip()
    if not title or not description or not requester:
        raise ValueError("Título, descrição e solicitante são obrigatórios.")
    if priority not in VALID_PRIORITIES:
        raise ValueError("Prioridade inválida.")

    with connect(db_path) as conn:
        cursor = conn.execute(
            """INSERT INTO requests (title, description, requester, priority)
               VALUES (?, ?, ?, ?)""",
            (title, description, requester, priority),
        )
        return cursor.lastrowid


def list_requests(db_path=None):
    with connect(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM requests ORDER BY created_at DESC, id DESC"
        ).fetchall()
        return [dict(row) for row in rows]


def search_requests(term, db_path=None):
    term = term.strip()
    pattern = f"%{term}%"
    with connect(db_path) as conn:
        rows = conn.execute(
            """SELECT * FROM requests
               WHERE title LIKE ? OR description LIKE ? OR requester LIKE ?
               ORDER BY created_at DESC, id DESC""",
            (pattern, pattern, pattern),
        ).fetchall()
        return [dict(row) for row in rows]


def update_status(request_id, status, db_path=None):
    if status not in VALID_STATUSES:
        raise ValueError("Status inválido.")
    with connect(db_path) as conn:
        cursor = conn.execute(
            """UPDATE requests
               SET status = ?, updated_at = CURRENT_TIMESTAMP
               WHERE id = ?""",
            (status, request_id),
        )
        return cursor.rowcount == 1


def build_report(db_path=None):
    with connect(db_path) as conn:
        by_status = conn.execute(
            "SELECT status, COUNT(*) AS total FROM requests GROUP BY status ORDER BY status"
        ).fetchall()
        by_priority = conn.execute(
            "SELECT priority, COUNT(*) AS total FROM requests GROUP BY priority ORDER BY priority"
        ).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM requests").fetchone()[0]
        return {
            "total": total,
            "by_status": {row["status"]: row["total"] for row in by_status},
            "by_priority": {row["priority"]: row["total"] for row in by_priority},
        }
