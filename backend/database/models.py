from dataclasses import dataclass

@dataclass
class Memory:
    id: int
    category: str
    content: str
    created_at: str