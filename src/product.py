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
        self.__price = price
        self.quantity = quantity

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return (
            self.name == other.name
            and self.description == other.description
            and self.__price == other.price
            and self.quantity == other.quantity
        )

    @classmethod
    def new_product(cls, product_data: dict, product_list: list = None):
        """Класс-метод для создания товара из словаря"""
        name = product_data.get('name')
        description = product_data.get('description')
        price = product_data.get('price')
        quantity = product_data.get('quantity')
        if product_list:
            for product in product_list:
                if product.name == name:
                    product.quantity += quantity
                    if price > product.price:
                        product.price = price
                    return product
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


if __name__ == "__main__":
    new_product1 = Product.new_product("Батончик", "Сладкие угощения", 65.5, 6)
    print(new_product1.name)
    print(new_product1.description)
    print(new_product1.price)
    print(new_product1.quantity)
    new_product1.price = 6
    print(new_product1.price)
