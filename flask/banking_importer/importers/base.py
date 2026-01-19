from abc import ABC, abstractmethod
from typing import Iterator, Dict


class BaseImporter(ABC):

    @abstractmethod
    def fetch(self) -> Iterator[Dict]:
        """Retorna registros normalizados um a um"""
        ...
