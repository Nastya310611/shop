import pytest

from src.category import Category
from src.product import Product


@pytest.fixture
def category():
    """Фикстура для класса Category"""
    return Category("Ноутбуки", "Ноутбуки для работы и игр", [])


@pytest.fixture
def product():
    """Фикстура для класса Product"""
    return Product("Aser", "Игровой ноутбук", 50000.0, 2)


@pytest.fixture
def product_2():
    """Фикстура для класса Product"""
    return Product("Irbis", "Стандартный ноутбук", 40000.0, 3)
