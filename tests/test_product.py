import pytest

from src.base_product import BaseProduct
from src.print_mixin import PrintMixin
from src.product import Product


def test_init_product(product):
    """Тестирование на корректность инициализации класса Product"""
    assert product.name == "Aser"
    assert product.description == "Игровой ноутбук"
    assert product.price == 50000.0
    assert product.quantity == 2


# def test_str_and_repr(product):
#     assert str(product) == "Aser, 50000.0 руб. Остаток: 2 шт."
#     assert repr(product) == "Aser, 50000.0 руб. Остаток: 2 шт."


def test_price_setter_valid(product):
    """Тест на корректную цену"""
    product.__price = 45000.0
    assert product.__price == 45000.0


def test_price_setter_invalid(product, capsys):
    """Тест на нулевую или отрицательную цену"""
    old_price = product.price
    product.price = -50
    assert product.price == old_price
    assert "Цена не должна быть нулевая или отрицательная"


def test_product_eq(product):
    """Тест сравнения двух товаров, случай равенства"""
    same_product = Product("Aser", "Игровой ноутбук", 50000.0, 2)
    different_product = Product("Lenovo", "Игровой ноутбук", 60000.0, 1)
    assert product == same_product
    assert product != different_product


def test_product_eq_different_type(product):
    """Тест на сравнение двух товаров, случай неравенства"""
    assert product != "Не продукт"
    assert product != 123


def test_new_product_no_list(product):
    assert product.name == "Aser"
    assert product.quantity == 2


def test_add(product, product_2):
    result = product + product_2
    assert result == 220000


def test_add_two_products(smartphone1, smartphone2):
    """Тест сложения двух Smartphone"""
    assert smartphone1 + smartphone2 == 180000.0 * 5 + 210000.0 * 8


def test_add_two_lawngrass(lawngrass1, lawngrass2):
    """Тест на сложение двух LawnGrass"""
    assert lawngrass1 + lawngrass2 == 500.0 * 20 + 450.0 * 15


def test_add_smartphone_and_lawngrass_raises(smartphone1, lawngrass1):
    """Тест на сложение двух разных категорий"""
    with pytest.raises(TypeError):
        smartphone1 + lawngrass1


def test_add_product_and_smartphone_raises(product, smartphone1):
    """Тест на сложение product и smartphone"""
    with pytest.raises(TypeError):
        product + smartphone1


def test_add_product_and_lawngrass_raises(product, lawngrass1):
    """Тест на сложение product и smartphone"""
    with pytest.raises(TypeError):
        product + lawngrass1


def test_product_inherits_print_mixin():
    """Тест на добавление PrintMixin в цепочку наследования Product"""
    assert issubclass(Product, PrintMixin)


def test_product_inherits_base_product():
    """Тест на наследования Product от BaseProduct"""
    assert issubclass(Product, BaseProduct)


def test_str_and_repr(smartphone1):
    """Тест на формат строки для repr"""
    assert (
        repr(smartphone1)
        == "Smartphone('Samsung Galaxy S23 Ultra', '256GB, Серый цвет, 200MP камера', 180000.0, 5)"
    )
