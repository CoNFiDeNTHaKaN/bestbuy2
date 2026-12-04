class Product:
    def __init__(self, name: str, price: float, quantity: int):
        if not name or not isinstance(name, str):
            raise ValueError("Product name cannot be empty.")

        self.name = name
        self._price = 0.0
        self._quantity = 0
        self.active = True
        self._promotion = None

        self.price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = float(value)

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int):
        if value < 0:
            raise ValueError("Quantity cannot be negative.")
        self._quantity = int(value)
        if self._quantity == 0:
            self.deactivate()

    @property
    def promotion(self):
        return self._promotion

    @promotion.setter
    def promotion(self, value):
        self._promotion = value

    def get_quantity(self) -> int:
        return self.quantity

    def set_quantity(self, quantity: int):
        self.quantity = quantity

    def get_promotion(self):
        return self.promotion

    def set_promotion(self, promotion):
        self.promotion = promotion

    def is_active(self) -> bool:
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def _promotion_text(self) -> str:
        return f", Promotion: {self.promotion.name}" if self.promotion else ""

    def __str__(self) -> str:
        return (
            f"{self.name}, Price: ${self.price}, "
            f"Quantity: {self.quantity}{self._promotion_text()}"
        )

    def __gt__(self, other) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price > other.price

    def __lt__(self, other) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def buy(self, quantity: int) -> float:
        if not self.active:
            raise Exception(f"Cannot purchase '{self.name}': product is inactive.")
        if quantity <= 0:
            raise ValueError("Purchase quantity must be greater than zero.")
        if quantity > self.quantity:
            raise ValueError(
                f"Insufficient stock for '{self.name}'. "
                f"Available: {self.quantity}, Requested: {quantity}"
            )

        if self.promotion:
            total_price = float(self.promotion.apply_promotion(self, quantity))
        else:
            total_price = float(self.price * quantity)

        self.quantity -= quantity
        return total_price


class NonStockedProduct(Product):
    def __init__(self, name: str, price: float):
        super().__init__(name, price, quantity=0)
        self.active = True

    @Product.quantity.setter
    def quantity(self, value: int):
        self._quantity = 0

    def __str__(self) -> str:
        return f"{self.name}, Price: ${self.price}, Quantity: Unlimited{self._promotion_text()}"

    def buy(self, quantity: int) -> float:
        if not self.active:
            raise Exception(f"Cannot purchase '{self.name}': product is inactive.")
        if quantity <= 0:
            raise ValueError("Purchase quantity must be greater than zero.")

        if self.promotion:
            return float(self.promotion.apply_promotion(self, quantity))
        return float(self.price * quantity)


class LimitedProduct(Product):
    def __init__(self, name: str, price: float, quantity: int, maximum: int):
        super().__init__(name, price, quantity)
        if maximum <= 0:
            raise ValueError("Maximum purchase limit must be greater than zero.")
        self.maximum = int(maximum)

    def __str__(self) -> str:
        return (
            f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}, "
            f"Maximum: {self.maximum}{self._promotion_text()}"
        )

    def buy(self, quantity: int) -> float:
        if quantity > self.maximum:
            raise ValueError(
                f"Cannot purchase more than {self.maximum} of '{self.name}' in a single order."
            )
        return super().buy(quantity)
