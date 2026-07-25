from dataclasses import dataclass,field
from typing import Any, Dict

@dataclass
class ReconnectionStrategy:
    timeout: int
    max_retries: int
    user_agent: str
    backoff_factor: float
    allowed_methods: list[str] = field(default_factory=list)
    status_forcelist: list[int] = field(default_factory=list)

@dataclass
class SearchCriteria:
    tag: str
    attrs: Dict[str, Any] = field(default_factory=dict)