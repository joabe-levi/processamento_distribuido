from shared.contracts.import_command import ImportCommand
from banking_importer.producers.command_producer import CommandProducer
from config import IMPORT_COMMAND_TOPIC


class ImportService:

    @staticmethod
    def start(import_id: str, source: str, params: dict):
        command = ImportCommand(
            import_id=import_id,
            source=source,
            params=params
        )

        CommandProducer.send(
            topic=IMPORT_COMMAND_TOPIC,
            command=command
        )
