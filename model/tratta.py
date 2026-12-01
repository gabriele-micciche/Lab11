from dataclasses import dataclass
from datetime import timedelta


@dataclass
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    distanza: float
    tipo: str
    durata: timedelta
    anno: int

    def __str__(self):
        return f"Tratta {self.id}: {self.id_stazione1} - {self.id_stazione2} ({self.anno})"

    def __eq__(self, other):
        return isinstance(other, Tratta) and self.id == other.id

    def __hash__(self):
        return hash(self.id)