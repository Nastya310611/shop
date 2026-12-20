import pytest

from src.category import Category
from src.lawngrass import LawnGrass
from src.product import Product
from src.smartfone import Smartphone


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


@pytest.fixture
def product_3():
    """Фикстура для класса Product с продуктом с количеством 0"""
    return ("HP", "Стандартный ноутбук", 70000.0, 0)


@pytest.fixture
def smartphone1():
    """Фикстура для создания класса Smartphone"""
    return Smartphone(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )


@pytest.fixture
def smartphone2():
    """Фикстура для создания класса Smartphone"""
    return Smartphone(
        "Iphone 15", "512GB, Gray space",
        210000.0, 8, 98.2, "15",
        512, "Gray space"
    )


@pytest.fixture
def lawngrass1():
    """Фикстура для создания класса LawnGrass"""
    return LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )


@pytest.fixture
def lawngrass2():
    """Фикстура для создания класса LawnGrass"""
    return LawnGrass(
        "Газонная трава 2",
        "Выносливая трава",
        450.0,
        15,
        "США",
        "5 дней",
        "Темно-зеленый",
    )
