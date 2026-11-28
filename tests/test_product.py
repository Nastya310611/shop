def test_init_product(product):
    assert product.name == 'Aser'
    assert product.description == 'Игровой ноутбук'
    assert product.price == 50000.0
    assert product.quantity == 2
