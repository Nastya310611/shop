import pytest
from src.category import Category


@pytest.fixture
def category_fx():
    return Category('Ноутбуки', 'Ноутбуки для работы и игр', [])