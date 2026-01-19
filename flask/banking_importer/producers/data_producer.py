from confluent_kafka import Producer, KafkaException
import json
from config import KAFKA_BOOTSTRAP_SERVERS


class DataProducer:
    _producer = None
    _delivery_errors = 0

    @classmethod
    def _get_producer(cls):
        if cls._producer is None:
            cls._producer = Producer({
                "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
            })
        return cls._producer

    @classmethod
    def _delivery_report(cls, err, msg):
        if err is not None:
            cls._delivery_errors += 1

    @classmethod
    def send(cls, topic, import_id, payload):
        producer = cls._get_producer()
        try:
            producer.produce(
                topic=topic,
                key=str(import_id),
                value=json.dumps(payload).encode("utf-8"),
                on_delivery=cls._delivery_report,
            )
        except BufferError:
            producer.poll(1)  # drena fila e tenta de novo
            producer.produce(
                topic=topic,
                key=str(import_id),
                value=json.dumps(payload).encode("utf-8"),
                on_delivery=cls._delivery_report,
            )

        producer.poll(0)

    @classmethod
    def flush(cls):
        if not cls._producer:
            return

        remaining = cls._producer.flush(30)  # espera entregar tudo
        if remaining > 0 or cls._delivery_errors > 0:
            raise KafkaException(
                f"Kafka delivery failed. remaining={remaining} errors={cls._delivery_errors}"
            )
