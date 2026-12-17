from src.controllers.app_controllers import AuthController, MenuController, OrderController
from src.models.entities import OrderItem
from src.patterns.design_patterns import CardPayment, WalletPayment

def run_demo():
    auth = AuthController()
    menu = MenuController()
    orders = OrderController()

    # Module 1: Auth & RBAC
    customer = auth.register("Johnathan Kamel", "john@ecu.edu.eg", "Pass1234", "01012345678", "New Cairo, Egypt")
    logged_in = auth.login("john@ecu.edu.eg", "Pass1234")
    print(f"Logged in: {logged_in.full_name} ({logged_in.role})")

    # Module 2: Menu & Factory Pattern
    burger = menu.add_item("Classic Beef Burger", "Burgers", "Grilled patty, cheddar, lettuce", 8.50, True)
    pizza = menu.add_item("Seasonal Truffle Pizza", "Pizza", "Limited seasonal special", 12.00, False)

    # Module 3 & 4: Cart & Strategy Payment
    cart = [OrderItem(item=burger, quantity=2)]
    order = orders.place_order(logged_in, cart, logged_in.address, CardPayment("8899"))

    # Module 5: Live Order Tracking & Observer Pattern
    orders.update_order_status(order.order_id, "Preparing")
    orders.update_order_status(order.order_id, "Out for Delivery")

    # Module 6: Admin Revenue Audit
    print(f"Total Revenue: ${orders.calculate_total_revenue():.2f}")

if __name__ == "__main__":
    run_demo()
