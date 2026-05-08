from dataclasses import dataclass, asdict


@dataclass
class Product:
    article: str
    quantity: int
    price: float

    def to_dict(self):
        return asdict(self)
