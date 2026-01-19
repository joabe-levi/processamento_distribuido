from dataclasses import dataclass
from typing import Dict, Any


@dataclass(frozen=True)
class ImportCommand:
    import_id: str
    source: str
    params: Dict[str, Any]
