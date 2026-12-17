from typing import List, Dict
from src.models.entities import User, MenuItem, OrderItem, Order
from src.patterns.design_patterns import PaymentStrategy, CustomerNotificationObserver, MenuItemFactory

class AuthController:
    def __init__(self):
        self.users: Dict[str, User] = {}
        self._next_id = 1

    def register(self, full_name: str, email: str, password: str, phone: str, address: str, role: str = "CUSTOMER") -> User:
        if email in self.users:
            raise ValueError("Email already registered.")
        user = User(self._next_id, full_name, email, f"hashed_{password}", phone, address, role)
        self.users[email] = user
        self._next_id += 1
        return user

    def login(self, email: str, password: str) -> User:
        user = self.users.get(email)
        if not user or user.password_hash != f"hashed_{password}":
            raise ValueError("Invalid email or password.")
        return user


class MenuController:
    def __init__(self):
        self.items: List[MenuItem] = []

    def add_item(self, name: str, category: str, description: str, price: float, is_available: bool = True) -> MenuItem:
        item = MenuItemFactory.create_item(name, category, description, price, is_available)
        self.items.append(item)
        return item

    def browse(self, category: str = "ALL") -> List[MenuItem]:
        if category == "ALL":
            return self.items
        return [i for i in self.items if i.category.lower() == category.lower()]

    def toggle_availability(self, item_id: int) -> MenuItem:
        for item in self.items:
            if item.item_id == item_id:
                item.is_available = not item.is_available
                return item
        raise ValueError("Menu item not found.")


class OrderController:
    def __init__(self):
        self.orders: List[Order] = []
        self.notifier = CustomerNotificationObserver()
        self._next_order_id = 101

    def place_order(self, customer: User, cart_items: List[OrderItem], address: str, payment_strategy: PaymentStrategy) -> Order:
        if not cart_items:
            raise ValueError("Cannot place order with an empty cart.")
        for ci in cart_items:
            if not ci.item.is_available:
                raise ValueError(f"Item '{ci.item.name}' is currently unavailable.")

        total = round(sum(ci.subtotal for ci in cart_items), 2)
        receipt = payment_strategy.pay(total)

        order = Order(
            order_id=self._next_order_id,
            customer=customer,
            items=cart_items,
            delivery_address=address,
            payment_method=receipt["method"],
            total_amount=total,
        )
        order.attach(self.notifier)
        order.notify(f"Order #{order.order_id} placed successfully via {receipt['method']}.")
        self.orders.append(order)
        self._next_order_id += 1
        return order

    def update_order_status(self, order_id: int, status: str) -> Order:
        for order in self.orders:
            if order.order_id == order_id:
                order.set_status(status)
                return order
        raise ValueError("Order not found.")

    def calculate_total_revenue(self) -> float:
        return round(sum(o.total_amount for o in self.orders if o.status != "Cancelled"), 2)
