import pytest
from products import Product, NonStockedProduct, LimitedProduct
from promotions import Promotion, PercentDiscount, SecondHalfPrice, ThirdOneFree


def test_create_normal_product():
    product = Product("MacBook Air M2", price=1450, quantity=100)
    assert product.name == "MacBook Air M2"
    assert product.price == 1450.0
    assert product.quantity == 100
    assert product.is_active() is True


def test_create_product_invalid_details():
    # Empty name
    with pytest.raises(ValueError):
        Product("", price=1450, quantity=100)

    # Negative price
    with pytest.raises(ValueError):
        Product("MacBook Air M2", price=-10, quantity=100)

    # Negative quantity
    with pytest.raises(ValueError):
        Product("MacBook Air M2", price=1450, quantity=-5)


def test_product_becomes_inactive_at_zero_quantity():
    product = Product("Bose QuietComfort Earbuds", price=250, quantity=10)
    product.buy(10)
    assert product.get_quantity() == 0
    assert product.is_active() is False


def test_product_purchase_modifies_quantity_and_returns_output():
    product = Product("Google Pixel 7", price=500, quantity=250)
    total_price = product.buy(3)
    assert total_price == 1500.0
    assert product.get_quantity() == 247


def test_buying_larger_quantity_than_exists_raises_exception():
    product = Product("MacBook Air M2", price=1450, quantity=5)
    with pytest.raises(ValueError):
        product.buy(10)


def test_non_stocked_product():
    windows = NonStockedProduct("Windows License", price=125)
    assert windows.get_quantity() == 0
    assert windows.is_active() is True
    total = windows.buy(3)
    assert total == 375.0
    assert windows.get_quantity() == 0
    assert windows.is_active() is True


def test_limited_product():
    shipping = LimitedProduct("Shipping", price=10, quantity=250, maximum=1)
    total = shipping.buy(1)
    assert total == 10.0
    assert shipping.get_quantity() == 249

    with pytest.raises(ValueError):
        shipping.buy(2)


def test_promotion_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Promotion("Abstract Promo")


def test_percent_discount_promotion():
    windows = NonStockedProduct("Windows License", price=125)
    thirty_percent = PercentDiscount("30% off!", percent=30)
    windows.set_promotion(thirty_percent)
    assert windows.get_promotion() == thirty_percent
    assert windows.buy(2) == 175.0

    # Removing promotion restores normal price
    windows.set_promotion(None)
    assert windows.buy(2) == 250.0


def test_second_half_price_promotion():
    mac = Product("MacBook Air M2", price=1000, quantity=10)
    second_half = SecondHalfPrice("Second Half price!")
    mac.set_promotion(second_half)
    # 3 items: 1000 + 500 + 1000 = 2500
    assert mac.buy(3) == 2500.0
    assert mac.get_quantity() == 7


def test_third_one_free_promotion():
    earbuds = Product("Bose QuietComfort Earbuds", price=250, quantity=20)
    third_free = ThirdOneFree("Third One Free!")
    earbuds.set_promotion(third_free)
    # 4 items: pay for 3 (1 free) = 750
    assert earbuds.buy(4) == 750.0
    assert earbuds.get_quantity() == 16
