import psycopg2, hashlib
from datetime import datetime, timezone
from config import (
    POSTGRES_HOST,
    POSTGRES_PORT,
    POSTGRES_DB,
    POSTGRES_USER,
    POSTGRES_PASSWORD,
)


class TargetRepository:

    @staticmethod
    def _make_row_hash(row: dict) -> str:
        """
        Gera um hash determinístico para garantir idempotência.
        NULLs são tratados explicitamente.
        """
        key = (
            row.get("age"),
            row.get("job"),
            row.get("marital"),
            row.get("education"),
            row.get("duration"),
            row.get("campaign"),
            row.get("pdays"),
            row.get("previous"),
        )

        normalized = "|".join("" if v is None else str(v) for v in key)
        return hashlib.sha256(normalized.encode("utf-8")).hexdigest()

    @staticmethod
    def save(import_id, rows: list[dict]):
        if not rows:
            return

        conn = psycopg2.connect(
            host=POSTGRES_HOST,
            port=POSTGRES_PORT,
            dbname=POSTGRES_DB,
            user=POSTGRES_USER,
            password=POSTGRES_PASSWORD
        )
        cur = conn.cursor()

        query = """
        INSERT INTO banking_data (
            import_id, age, job, marital, education, "default",
            housing, loan, contact, month, day_of_week,
            duration, campaign, pdays, previous, poutcome,
            emp_var_rate, cons_price_idx, cons_conf_idx,
            euribor3m, nr_employed, y, created_at, row_hash
        ) VALUES (
            %(import_id)s, %(age)s, %(job)s, %(marital)s, %(education)s, %(default)s,
            %(housing)s, %(loan)s, %(contact)s, %(month)s, %(day_of_week)s,
            %(duration)s, %(campaign)s, %(pdays)s, %(previous)s, %(poutcome)s,
            %(emp_var_rate)s, %(cons_price_idx)s, %(cons_conf_idx)s,
            %(euribor3m)s, %(nr_employed)s, %(y)s, %(created_at)s, %(row_hash)s
        )
        ON CONFLICT ON CONSTRAINT uq_banking_data_row_hash
        DO NOTHING
        """

        now = datetime.now(timezone.utc)

        try:
            for row in rows:
                row["import_id"] = import_id
                row["created_at"] = now
                row["row_hash"] = TargetRepository._make_row_hash(row)

                cur.execute(query, row)

            conn.commit()

        except Exception as e:
            conn.rollback()
            raise RuntimeError(f"Error saving data to target repository: {e}")

        finally:
            cur.close()
            conn.close()
