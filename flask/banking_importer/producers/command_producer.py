import json
from dataclasses import asdict
from confluent_kafka import Producer
from config import KAFKA_BOOTSTRAP_SERVERS

producer = Producer({
    "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS
})


class CommandProducer:

    @staticmethod
    def send(topic: str, command):
        producer.produce(
            topic=topic,
            value=json.dumps(asdict(command)).encode("utf-8")
        )
        producer.poll(0)

    @staticmethod
    def flush():
        producer.flush()
