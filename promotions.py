from abc import ABC, abstractmethod


class Promotion(ABC):
    def __init__(self, name: str):
        if not name or not isinstance(name, str):
            raise ValueError("Promotion name cannot be empty.")
        self.name = name

    @abstractmethod
    def apply_promotion(self, product, quantity: int) -> float:
        pass


class PercentDiscount(Promotion):
    def __init__(self, name: str, percent: float):
        super().__init__(name)
        if percent < 0 or percent > 100:
            raise ValueError("Discount percent must be between 0 and 100.")
        self.percent = float(percent)

    def apply_promotion(self, product, quantity: int) -> float:
        total = product.price * quantity
        discount = total * (self.percent / 100.0)
        return float(total - discount)


class SecondHalfPrice(Promotion):
    def apply_promotion(self, product, quantity: int) -> float:
        pairs = quantity // 2
        remainder = quantity % 2
        total = (pairs * 1.5 * product.price) + (remainder * product.price)
        return float(total)


class ThirdOneFree(Promotion):
    def apply_promotion(self, product, quantity: int) -> float:
        free_items = quantity // 3
        paid_items = quantity - free_items
        return float(paid_items * product.price)
