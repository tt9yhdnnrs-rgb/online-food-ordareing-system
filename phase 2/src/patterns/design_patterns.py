from abc import ABC, abstractmethod
from src.models.entities import MenuItem

# 1. STRATEGY PATTERN — Flexible Payment Methods
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> dict:
        pass

class CashPayment(PaymentStrategy):
    def pay(self, amount: float) -> dict:
        return {"method": "Cash on Delivery", "amount": amount, "status": "PENDING_COLLECTION"}

class CardPayment(PaymentStrategy):
    def __init__(self, card_last4: str = "4242"):
        self.card_last4 = card_last4

    def pay(self, amount: float) -> dict:
        return {"method": f"Credit Card (**** {self.card_last4})", "amount": amount, "status": "PAID"}

class WalletPayment(PaymentStrategy):
    def __init__(self, wallet_number: str = "01000000000"):
        self.wallet_number = wallet_number

    def pay(self, amount: float) -> dict:
        return {"method": f"Mobile Wallet ({self.wallet_number})", "amount": amount, "status": "PAID"}


# 2. OBSERVER PATTERN — Live Order Status Notifications
class OrderObserver(ABC):
    @abstractmethod
    def update(self, order_id: int, status: str, message: str) -> None:
        pass

class CustomerNotificationObserver(OrderObserver):
    def __init__(self):
        self.logs = []

    def update(self, order_id: int, status: str, message: str) -> None:
        entry = f"[Notification] {message}"
        self.logs.append(entry)
        print(entry)


# 3. FACTORY PATTERN — Standardized Menu Item Creation
class MenuItemFactory:
    _counter = 1

    @classmethod
    def create_item(cls, name: str, category: str, description: str, price: float, is_available: bool = True) -> MenuItem:
        if price <= 0:
            raise ValueError("Item price must be greater than zero.")
        item = MenuItem(
            item_id=cls._counter,
            name=name,
            category=category,
            description=description,
            price=round(price, 2),
            is_available=is_available,
        )
        cls._counter += 1
        return item
