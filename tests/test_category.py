from src.category import Category
from src.product import Product


def test_init_category(category):
    """Тестирование на корректность инициализации класса Category"""
    assert category.name == "Ноутбуки"
    assert category.description == "Ноутбуки для работы и игр"
    assert category.products == []


def test_category_count(category, product):
    """Проверка корректной работы подсчета категорий"""
    count = Category.category_count
    Category(
        name="Телевизоры", description="Досуг, просмотр фильмов",
        products=[product]
    )
    assert Category.category_count == count + 1


def test_product_count(category):
    """Проверка что при создании категории счетчик товаров увеличивается"""
    count = Category.product_count
    product1 = Product(
        name="LG", description="Высокая производительность",
        price=35000.0, quantity=4
    )
    product2 = Product(
        name="Samsung", description="Высокое качество",
        price=60000.0, quantity=1
    )
    new_category = Category(
        name="Телевизоры",
        description="Досуг, просмотр фильмов",
        products=[product1, product2],
    )
    assert len(new_category.products) == 2
    assert Category.product_count == count + 2
