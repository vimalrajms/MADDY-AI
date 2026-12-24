from database.connection import get_connection


def validate_memory(category, content):
    if not isinstance(content, str):
        return False, "Memory content must be text."

    content = content.strip()

    if not content:
        return False, "Memory cannot be empty."

    invalid_values = ["?", "??", ".", "-", "none", "null"]

    if content.lower() in invalid_values:
        return False, "Invalid memory content."

    if len(content) < 3:
        return False, "Memory is too short."

    if not isinstance(category, str) or not category.strip():
        return False, "Memory category is required."

    return True, "Valid"


def save_memory(category, content, confirmed=False):
    if not confirmed:
        return {
            "success": False,
            "message": "Confirmation required."
        }

    valid, message = validate_memory(category, content)

    if not valid:
        return {
            "success": False,
            "message": message
        }

    category = category.strip()
    content = content.strip()

    with get_connection() as connection:
        existing = connection.execute(
            """
            SELECT id FROM memories
            WHERE LOWER(TRIM(content)) = LOWER(TRIM(?))
            AND LOWER(TRIM(category)) = LOWER(TRIM(?))
            LIMIT 1
            """,
            (content, category)
        ).fetchone()

        if existing:
            return {
                "success": False,
                "message": "This memory already exists.",
                "memory_id": existing["id"]
            }

        cursor = connection.execute(
            """
            INSERT INTO memories (category, content)
            VALUES (?, ?)
            """,
            (category, content)
        )

        connection.commit()

    return {
        "success": True,
        "memory_id": cursor.lastrowid,
        "message": "Memory saved successfully."
    }


def get_memories():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM memories ORDER BY id DESC"
        ).fetchall()

    return [dict(row) for row in rows]


def get_memory_by_id(memory_id):
    if isinstance(memory_id, bool) or not isinstance(memory_id, int) or memory_id <= 0:
        return None

    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM memories WHERE id = ?",
            (memory_id,)
        ).fetchone()

    return dict(row) if row else None


def search_memory(keyword):
    if not isinstance(keyword, str) or not keyword.strip():
        return []

    keyword = keyword.strip()

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT * FROM memories
            WHERE content LIKE ? OR category LIKE ?
            ORDER BY id DESC
            """,
            (f"%{keyword}%", f"%{keyword}%")
        ).fetchall()

    return [dict(row) for row in rows]


def update_memory(memory_id, new_content, confirmed=False):
    if not confirmed:
        return {
            "success": False,
            "message": "Confirmation required."
        }

    if isinstance(memory_id, bool) or not isinstance(memory_id, int) or memory_id <= 0:
        return {
            "success": False,
            "message": "Invalid memory ID."
        }

    with get_connection() as connection:
        existing = connection.execute(
            """
            SELECT id, category, content
            FROM memories
            WHERE id = ?
            """,
            (memory_id,)
        ).fetchone()

        if not existing:
            return {
                "success": False,
                "message": "Memory not found."
            }

        category = existing["category"]

        valid, message = validate_memory(
            category,
            new_content
        )

        if not valid:
            return {
                "success": False,
                "message": message
            }

        new_content = new_content.strip()

        if new_content.lower() == existing["content"].strip().lower():
            return {
                "success": False,
                "message": "Memory content is unchanged.",
                "memory_id": memory_id
            }

        duplicate = connection.execute(
            """
            SELECT id FROM memories
            WHERE LOWER(TRIM(content)) = LOWER(TRIM(?))
            AND LOWER(TRIM(category)) = LOWER(TRIM(?))
            AND id != ?
            LIMIT 1
            """,
            (new_content, category, memory_id)
        ).fetchone()

        if duplicate:
            return {
                "success": False,
                "message": "This memory already exists.",
                "memory_id": duplicate["id"]
            }

        connection.execute(
            """
            UPDATE memories
            SET content = ?
            WHERE id = ?
            """,
            (new_content, memory_id)
        )

        connection.commit()

    return {
        "success": True,
        "message": "Memory updated successfully.",
        "memory_id": memory_id
    }


def delete_memory(memory_id):
    if isinstance(memory_id, bool) or not isinstance(memory_id, int) or memory_id <= 0:
        return False

    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM memories WHERE id = ?",
            (memory_id,)
        )

        connection.commit()

    return cursor.rowcount > 0