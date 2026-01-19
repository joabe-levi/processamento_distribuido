from dataclasses import dataclass
from typing import Optional
from shared.enums.import_status import ImportStatus


@dataclass
class ImportStatusSchema:
    import_id: str
    status: ImportStatus
    processed: int
    total: Optional[int]
    percent: Optional[float]
