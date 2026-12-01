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
