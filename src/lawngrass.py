from src.category import Category
from src.product import Product


class LawnGrass(Category):
    """Класс для категории Трава газонная"""
    country: str
    germination_period: int
    color: str

    def __init__(self, name: str, description: str, price: float, quantity: int, country: str,
                 germination_period: int, color: str):
        super().__init__(self, name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color