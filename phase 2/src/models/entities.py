from dataclasses import dataclass, field
from datetime import datetime
from typing import List

@dataclass
class User:
    user_id: int
    full_name: str
    email: str
    password_hash: str
    phone: str
    address: str
    role: str = "CUSTOMER"  # CUSTOMER or ADMIN

@dataclass
class MenuItem:
    item_id: int
    name: str
    category: str
    description: str
    price: float
    is_available: bool = True

@dataclass
class OrderItem:
    item: MenuItem
    quantity: int

    @property
    def subtotal(self) -> float:
        return round(self.item.price * self.quantity, 2)

@dataclass
class Order:
    order_id: int
    customer: User
    items: List[OrderItem]
    delivery_address: str
    payment_method: str
    total_amount: float
    status: str = "Pending"
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"))
    _observers: list = field(default_factory=list, repr=False)

    def attach(self, observer) -> None:
        self._observers.append(observer)

    def notify(self, message: str) -> None:
        for obs in self._observers:
            obs.update(self.order_id, self.status, message)

    def set_status(self, new_status: str) -> None:
        self.status = new_status
        self.notify(f"Order #{self.order_id} status updated to '{new_status}'.")

    def cancel(self) -> bool:
        if self.status != "Pending":
            raise ValueError("Business Rule Violation: Order cannot be cancelled once status is 'Preparing' or later.")
        self.set_status("Cancelled")
        return True
