import pytest
from src.category import Category
from src.product import Product


@pytest.fixture
def category():
    return Category('Ноутбуки', 'Ноутбуки для работы и игр', [])


@pytest.fixture
def product():
    return Product('Aser', 'Игровой ноутбук', 50000.0, 2)