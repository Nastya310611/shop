from src.base_product import BaseProduct
from src.print_mixin import PrintMixin


class Product(BaseProduct, PrintMixin):
    """Класс для отображения продуктов"""

    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Метод для инициализации экземпляра класса Product"""
        self.name = name
        self.description = description
        self.__price = price
        if quantity > 0:
            self.quantity = quantity
        else:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        super().__init__()

    def __str__(self):
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    # def __repr__(self):
    #     return str(self)

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return (
            self.name == other.name
            and self.description == other.description
            and self.__price == other.price
            and self.quantity == other.quantity
        )

    def __add__(self, other):
        if type(self) is type(other):
            return self.__price * self.quantity + other.price * other.quantity
        else:
            raise TypeError("Складывать можно только товары одного класса")

    @classmethod
    def new_product(cls, product_data: dict):
        """Класс-метод для создания товара из словаря"""
        name = product_data.get("name")
        description = product_data.get("description")
        price = product_data.get("price")
        quantity = product_data.get("quantity")
        return cls(name, description, price, quantity)

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price: float):
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        if new_price < self.__price:
            confirmation = input(
                "Вы уверены, что хотите понизить цену? yes - y/ no - n"
            )
            if confirmation.lower() == "y":
                self.__price = new_price
            return
        self.__price = new_price
