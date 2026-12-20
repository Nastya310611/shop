from src.product import Product


class Category:
    """Класс для отображения категорий"""

    name: str
    description: str
    products: list[Product]

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        """Метод для инициализации экземпляра класса Category"""
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product):
        if isinstance(product, Product):
            Category.product_count += 1
            for existing_product in self.__products:
                if existing_product.name == product.name:
                    existing_product.quantity += product.quantity
                    if product.price > existing_product.price:
                        existing_product.price = product.price
                    return
            self.__products.append(product)
        else:
            raise TypeError("В категорию можно " "добавлять только товары(Product)")

    def middle_price(self):
        try:
            return sum(product.price for product in self.__products) / len(
                self.__products
            )
        except ZeroDivisionError:
            return 0

    @property
    def products(self):
        result = ''
        for product in self.__products:
            result += (
                f"{product.name}, "
                f"{product.price} руб. Остаток: {product.quantity} шт.\n"
            )
        return result.strip()

    def __str__(self):
        total_quantity = 0
        for product in self.__products:
            total_quantity += product.quantity
        return f"{self.name}, {total_quantity} шт.\n"
