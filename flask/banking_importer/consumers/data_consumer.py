import json, time
from confluent_kafka import Consumer

from banking_importer.repositories.target_repository import TargetRepository
from banking_importer.progress.redis_progress import RedisProgress

from config import (
    KAFKA_BOOTSTRAP_SERVERS,
    IMPORT_DATA_TOPIC,
)


BATCH_SIZE = 200
FLUSH_INTERVAL = 3


def flush_batch(consumer, import_id, batch):
    if not batch:
        return

    TargetRepository.save(import_id, batch)
    batch.clear()
    consumer.commit()


def run():
    consumer = Consumer({
        "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
        "group.id": "import-data-worker",
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False,
    })

    consumer.subscribe([IMPORT_DATA_TOPIC])

    batch = []
    current_import_id = None
    last_flush = time.time()

    while True:
        msg = consumer.poll(1.0)

        # 🔹 flush por tempo (idle)
        if (time.time() - last_flush) >= FLUSH_INTERVAL:
            flush_batch(consumer, current_import_id, batch)
            last_flush = time.time()

        if not msg or msg.error():
            continue

        try:
            import_id = msg.key().decode() if msg.key() else None
            data = json.loads(msg.value())

            if import_id is None:
                continue

            if current_import_id is None:
                current_import_id = import_id

            # 🔹 troca de importação
            if import_id != current_import_id:
                flush_batch(consumer, current_import_id, batch)
                current_import_id = import_id
                last_flush = time.time()

            batch.append(data)

            # 🔹 flush por tamanho
            if len(batch) >= BATCH_SIZE:
                flush_batch(consumer, import_id, batch)
                last_flush = time.time()

        except Exception as err:
            progress = RedisProgress(import_id)
            progress.fail(str(err))
            raise


if __name__ == "__main__":
    run()
