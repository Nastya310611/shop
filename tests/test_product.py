from src.product import Product
import pytest

def test_init_product(product):
    """Тестирование на корректность инициализации класса Product"""
    assert product.name == "Aser"
    assert product.description == "Игровой ноутбук"
    assert product.price == 50000.0
    assert product.quantity == 2


def test_price_setter_valid(product):
    """Тест на корректную цену"""
    product.__price = 45000.0
    assert product.__price == 45000.0


def test_price_setter_invalid(product, capsys):
    """Тест на нулевую или отрицательную цену"""
    old_price = product.price
    product.price = -50
    assert product.price == old_price
    captured = capsys.readouterr()
    assert 'Цена не должна быть нулевая или отрицательная'


def test_product_eq(product):
    """Тест сравнения двух товаров"""
    same_product = Product("Aser", "Игровой ноутбук", 50000.0, 2)
    different_product = Product('Lenovo', 'Игровой ноутбук', 60000.0, 1)
    assert product == same_product
    assert product != different_product
