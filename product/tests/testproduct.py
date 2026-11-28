import pytest

from product.factories import CategoryFactory, ProductFactory


@pytest.fixture
def product_created():
    return ProductFactory(price=99)


@pytest.mark.django_db
def test_product(product_created):
    assert product_created.price == 99
    assert product_created.category.exists()


@pytest.fixture
def category_created():
    return CategoryFactory(
        title="eletronico",
        description="descricao_teste",
        active=False,
    )


@pytest.mark.django_db
def test_category(category_created):
    assert category_created.title == "eletronico"
    assert category_created.description == "descricao_teste"
    assert category_created.active is False
