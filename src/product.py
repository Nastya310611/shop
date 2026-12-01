class Product:
    """Класс для отображения продуктов"""

    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name: str, description: str,
                 price: float, quantity: int):
        """Метод для инициализации экземпляра класса Product"""
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name
