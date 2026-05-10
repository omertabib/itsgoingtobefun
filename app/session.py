from dataclasses import dataclass, field
from typing import Dict, Optional, Set


@dataclass
class SessionState:
    progress: int = 0
    asked_question_ids: Set[int] = field(default_factory=set)
    current_question_id: Optional[int] = None


# Module-level singleton — the entire in-memory session store.
# Lives here so all modules that import `sessions` share the same dict object.
sessions: Dict[str, SessionState] = {}
