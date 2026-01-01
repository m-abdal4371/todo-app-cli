from dataclasses import dataclass, field
from uuid import UUID, uuid4

@dataclass
class Task:
    """Represents a single ToDo task item."""
    id: UUID = field(default_factory=uuid4, init=False)
    title: str
    description: str
    completed: bool = False
