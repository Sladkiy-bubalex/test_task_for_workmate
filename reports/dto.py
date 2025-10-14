from dataclasses import dataclass


@dataclass
class ProductDTO:
    name: str
    brand: str
    rating: float
    price: float

    @staticmethod
    def from_dict(data: dict) -> "ProductDTO":
        return ProductDTO(
            name=data.get("name", ""),
            brand=data.get("brand", ""),
            rating=float(data.get("rating", 0)),
            price=float(data.get("price", 0))
        )
