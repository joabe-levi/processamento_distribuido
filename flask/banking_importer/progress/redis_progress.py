import redis, time
from config import REDIS_URL
from shared.enums.import_status import ImportStatus

redis_client = redis.from_url(REDIS_URL, decode_responses=True)


class RedisProgress:
    def __init__(self, import_id: str):
        self.import_id = import_id

    def _key(self, name: str) -> str:
        return f"import:{self.import_id}:{name}"

    # ===============================
    # Lifecycle (event-driven)
    # ===============================
    def start(self):
        """
        Marca o início da importação.
        """
        redis_client.set(self._key("status"), ImportStatus.RUNNING.value)
        redis_client.set(self._key("processed"), 0)
        redis_client.set(self._key("started_at"), time.time())

    def finish(self):
        """
        Marca finalização com sucesso.
        """
        redis_client.set(self._key("status"), ImportStatus.DONE.value)
        redis_client.set(self._key("finished_at"), time.time())

    def fail(self, error: str | None = None):
        """
        Marca falha terminal da importação.
        """
        redis_client.set(self._key("status"), ImportStatus.FAILED.value)
        redis_client.set(self._key("finished_at"), time.time())
        if error:
            redis_client.set(self._key("error"), error)

    # ===============================
    # Progress
    # ===============================
    def set_total(self, total: int):
        """
        Define o total de itens a serem processados.
        Deve ser chamado ANTES do loop principal.
        """
        redis_client.set(self._key("total"), total)

    def increment(self, step: int = 1):
        """
        Incrementa o contador de itens processados.
        """
        redis_client.incrby(self._key("processed"), step)

    def set_processed(self, value: int):
        """
        Define explicitamente o valor processado
        (uso raro, mas útil para correções).
        """
        redis_client.set(self._key("processed"), value)
