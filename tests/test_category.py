import pytest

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


def test_add_product(product, category):
    """Тест на проверку добавления нового продукта"""
    count = Category.product_count
    new_product = Product("Aser", "Игровой ноутбук", 50000.0, 2)
    assert new_product == product
    category.add_product(new_product)
    assert Category.product_count == count + 1


def test_products_str(category, product):
    """Тест вывода списка товаров в виде строки"""
    category.add_product(product)
    expected_output = "Aser, 50000.0 руб. Остаток: 2 шт.\n"
    assert str(category) == expected_output


def test_empty_category_products(category):
    """Тест вывода товаров для пустой категории"""
    assert category.products == []


def test_private_products_attribute(category):
    """Тест на скрытие атрибута _products"""
    with pytest.raises(AttributeError):
        _ = category.__products


def test_new_product_found_price_higher(category, product):
    """Тест на проверку добавления продукта с одинаковым названием,
    но цена выше"""
    category.add_product(product)
    new_product = Product('Aser', 'Игровой ноутбук', 60000.0, 3)
    category.add_product(new_product)
    assert len(category._Category__products) == 1
    merged_product = category._Category__products[0]
    assert  merged_product.quantity == 5
    assert  merged_product.price == 60000.0


def test_new_product_found_price_lower(category, product):
    """Тест на проверку добавления продукта с одинаковым названием,
    но цена выше"""
    category.add_product(product)
    new_product = Product('Aser', 'Игровой ноутбук', 40000.0, 3)
    category.add_product(new_product)
    assert len(category._Category__products) == 1
    merged_product = category._Category__products[0]
    assert  merged_product.quantity == 5
    assert  merged_product.price == 50000.0

