import json
from confluent_kafka import Consumer

from shared.contracts.import_command import ImportCommand
from banking_importer.importers.csv_importer import CSVImporter
from banking_importer.producers.data_producer import DataProducer
from banking_importer.progress.redis_progress import RedisProgress

from config import (
    KAFKA_BOOTSTRAP_SERVERS,
    IMPORT_COMMAND_TOPIC,
    IMPORT_DATA_TOPIC,
)


def run():
    consumer = Consumer({
        "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
        "group.id": "import-command-worker",
        "auto.offset.reset": "earliest",
    })

    consumer.subscribe([IMPORT_COMMAND_TOPIC])

    while True:
        msg = consumer.poll(1.0)
        if not msg or msg.error():
            continue

        command = ImportCommand(**json.loads(msg.value()))
        progress = RedisProgress(command.import_id)

        try:
            progress.start()
            importer = CSVImporter(command.params["url"])

            produced = 0
            for row in importer.fetch():
                DataProducer.send(
                    topic=IMPORT_DATA_TOPIC,
                    import_id=command.import_id,
                    payload=row
                )
                produced += 1
                progress.increment()

            DataProducer.flush()

            progress.finish()

        except Exception as err:
            progress.fail(str(err))
            raise


if __name__ == "__main__":
    run()
