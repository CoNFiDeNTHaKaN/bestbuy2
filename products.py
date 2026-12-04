class Product:
    def __init__(self, name: str, price: float, quantity: int):
        if not name or not isinstance(name, str):
            raise ValueError("Product name cannot be empty.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.active = True
        self.promotion = None

    def get_quantity(self) -> int:
        return self.quantity

    def set_quantity(self, quantity: int):
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def get_promotion(self):
        return self.promotion

    def set_promotion(self, promotion):
        self.promotion = promotion

    def _promotion_text(self) -> str:
        return f", Promotion: {self.promotion.name}" if self.promotion else ""

    def show(self):
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}{self._promotion_text()}")

    def buy(self, quantity: int) -> float:
        if not self.active:
            raise Exception(f"Cannot purchase '{self.name}': product is inactive.")
        if quantity <= 0:
            raise ValueError("Purchase quantity must be greater than zero.")
        if quantity > self.quantity:
            raise ValueError(
                f"Insufficient stock for '{self.name}'. Available: {self.quantity}, Requested: {quantity}"
            )

        if self.promotion:
            total_price = float(self.promotion.apply_promotion(self, quantity))
        else:
            total_price = float(self.price * quantity)

        self.set_quantity(self.quantity - quantity)
        return total_price


class NonStockedProduct(Product):
    def __init__(self, name: str, price: float):
        super().__init__(name, price, quantity=0)

    def set_quantity(self, quantity: int):
        self.quantity = 0

    def show(self):
        print(f"{self.name}, Price: {self.price}, Quantity: Unlimited{self._promotion_text()}")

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

    def show(self):
        print(
            f"{self.name}, Price: {self.price}, Quantity: {self.quantity}, "
            f"Maximum: {self.maximum}{self._promotion_text()}"
        )

    def buy(self, quantity: int) -> float:
        if quantity > self.maximum:
            raise ValueError(
                f"Cannot purchase more than {self.maximum} of '{self.name}' in a single order."
            )
        return super().buy(quantity)
