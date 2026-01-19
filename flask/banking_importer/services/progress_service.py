import redis, time
from config import REDIS_URL
from shared.enums.import_status import ImportStatus

redis_client = redis.from_url(REDIS_URL, decode_responses=True)


class ProgressService:

    @staticmethod
    def get_status(import_id):
        processed = int(redis_client.get(f"import:{import_id}:processed") or 0)
        total_raw = redis_client.get(f"import:{import_id}:total")
        total = int(total_raw) if total_raw else None

        status = redis_client.get(
            f"import:{import_id}:status"
        ) or ImportStatus.PENDING.value

        started_at = redis_client.get(f"import:{import_id}:started_at")
        finished_at = redis_client.get(f"import:{import_id}:finished_at")

        duration_seconds = None
        if started_at:
            end = float(finished_at) if finished_at else time.time()
            duration_seconds = round(end - float(started_at), 2)

        percent = (processed / total) * 100 if total else None

        return {
            "import_id": import_id,
            "status": status,
            "processed": processed,
            "total": total,
            "percent": percent,
            "duration_seconds": duration_seconds,
        }
