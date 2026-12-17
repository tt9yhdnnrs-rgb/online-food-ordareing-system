# Software Requirements Specification (SRS) — Phase 2 (Updated)
**Project Title:** Online Food Ordering System (QuickBite)  
**Course:** Software Engineering (CSC3201) — Level 3  
**Instructor:** Dr. Heba Hamdy  
**Institution:** Egyptian Chinese University (ECU) — Faculty of Computers and Information  
**Version:** 2.0 (Phase 2 — Matches End System)  

---

## 1. Introduction
### 1.1 Purpose
This Software Requirements Specification (SRS) document specifies the updated functional, non-functional, architectural, and database requirements for **Version 2.0** of the **Online Food Ordering System**, aligned directly with the implemented MVC application, UML models, and manual test suite.

### 1.2 Document Conventions & IEEE Traceability
Requirements follow IEEE Std 830 conventions and are tagged uniquely (`REQ-1` through `REQ-12`) with explicit priority levels (`High`, `Medium`, `Low`) and mapped directly to Jira Epics/User Stories and System Modules.

### 1.3 Product Scope
The system automates restaurant menu browsing, cart management, checkout with multiple payment methods, live order tracking, and administrative oversight over menu availability, orders, users, and financial transactions.

---

## 2. Agile & Jira Project Management Evidence (`< Jira Required >`)
Development was organized on **Jira** using Scrum methodology across 3 Sprints:
* **Project Key:** `OFOS`
* **Workflow Columns:** `To Do` -> `In Progress` -> `In Review / Testing` -> `Done`

| Jira Key | Issue Type | Summary | Linked REQ | Sprint | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `OFOS-1` | Epic | User Registration, Authentication & RBAC | REQ-1, REQ-2 | Sprint 1 | Done |
| `OFOS-2` | Story | Categorized Menu Browsing & Item Details | REQ-3, REQ-4 | Sprint 1 | Done |
| `OFOS-3` | Story | Shopping Cart Add/Update/Remove & Total Calculation | REQ-5 | Sprint 2 | Done |
| `OFOS-4` | Story | Checkout Flow & Strategy Payment Processing | REQ-6 | Sprint 2 | Done |
| `OFOS-5` | Story | Live Order Tracking & Observer Notifications | REQ-7 | Sprint 2 | Done |
| `OFOS-6` | Story | Admin Menu CRUD & Seasonal Availability Toggle | REQ-8, REQ-9 | Sprint 3 | Done |
| `OFOS-7` | Story | Admin Order Status Updates & Transaction Audit Report | REQ-10, REQ-11, REQ-12 | Sprint 3 | Done |
| `OFOS-8` | Task | Manual Test Execution & Recorded Video Verification | All REQs | Sprint 3 | Done |

---

## 3. Functional & Non-Functional Requirements

### 3.1 Functional Requirements (Aligned with End System)
* **REQ-1 (Register - High):** Users register with Full Name, Email, Password, Phone, and Delivery Address.
* **REQ-2 (Login - High):** Registered Customers and Admins authenticate using email and password with role-based redirection.
* **REQ-3 (Menu List - High):** System displays food items grouped by categories (`Burgers`, `Pizza`, `Fried Chicken`, `Drinks`, `Desserts`).
* **REQ-4 (Item Details - High):** Each menu card/modal displays Name, Image, Ingredients/Description, Price, and Availability badge.
* **REQ-5 (Cart Management - High):** Customers add available items to cart, increment/decrement quantities, remove items, and view real-time subtotal, delivery fee, and grand total.
* **REQ-6 (Payment Checkout - High):** Customers select a payment strategy (`Cash on Delivery`, `Credit/Debit Card`, `Mobile Wallet`) and confirm orders.
* **REQ-7 (Order Tracking - Medium):** Customers track live order states (`Pending` -> `Preparing` -> `Out for Delivery` -> `Delivered`) and may cancel while `Pending`.
* **REQ-8 (Add Food Items - High):** Admin adds new dishes with Name, Category, Description, Price, and Image.
* **REQ-9 (Manage Food Items - High):** Admin edits prices/details, deletes items, and toggles `Available` / `Seasonal Disabled` status.
* **REQ-10 (View & Update Orders - High):** Admin views incoming orders and updates order status in real time.
* **REQ-11 (View Transactions - High):** Admin filters completed transactions by date range and views total summed revenue.
* **REQ-12 (View Users - High):** Admin views registered customer records.

### 3.2 Non-Functional Requirements
* **NFR-1 Performance:** Menu filtering and cart recalculations complete in `< 2 seconds`.
* **NFR-2 Security:** Passwords hashed before persistence; strict RBAC separates Customer and Admin actions.
* **NFR-3 Usability & Responsiveness:** Built with Bootstrap 5 grid and responsive components supporting mobile (`375px`), tablet (`768px`), and desktop (`1280px+`).
* **NFR-4 Reliability & Business Integrity:** Disabled/seasonal items cannot be added to cart; orders cannot be cancelled once status reaches `Preparing`.

---

## 4. Use-Case Specifications

### 4.1 General Use-Case Diagram (Mermaid)
```mermaid
flowchart LR
    Customer((Customer))
    Admin((Administrator))

    subgraph Online Food Ordering System
        UC1[Register & Login]
        UC2[Browse Categorized Menu]
        UC3[Manage Shopping Cart]
        UC4[Checkout & Pay Order]
        UC5[Track & Cancel Order]
        UC6[Manage Menu & Seasonal Toggle]
        UC7[Update Order Status]
        UC8[View Transactions & Users]
    end

    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
    Customer --> UC5

    Admin --> UC1
    Admin --> UC6
    Admin --> UC7
    Admin --> UC8
```

### 4.2 Detailed Use-Case Descriptions

#### Use Case `UC-04`: Checkout & Pay Order
* **Primary Actor:** Customer
* **Preconditions:** Customer is logged in; shopping cart contains at least 1 available item; delivery address is provided.
* **Main Flow:**
  1. Customer clicks **Proceed to Checkout**.
  2. System displays cart summary, delivery address, and payment options.
  3. Customer selects a payment method (`Cash`, `Card`, or `Wallet`) and clicks **Confirm Order**.
  4. System executes the selected `PaymentStrategy`, persists the `Order` (`Pending`) and `OrderItems`, clears the cart, and notifies the customer via `OrderObserver`.
* **Alternative Flow:**
  * **A1 (Empty Cart / Missing Address):** System blocks checkout and displays validation alert.
  * **A2 (Item Disabled During Checkout):** System alerts user to remove the unavailable item before proceeding.
* **Postconditions:** Order record created with unique `order_id`; transaction logged for Admin audit.

#### Use Case `UC-06`: Manage Menu & Seasonal Toggle
* **Primary Actor:** Administrator
* **Preconditions:** Admin is authenticated in the Admin Dashboard.
* **Main Flow:**
  1. Admin navigates to **Menu Management**.
  2. Admin adds a new dish, edits price, deletes an item, or toggles the **Available / Out of Season** switch.
  3. System updates the database and immediately reflects the availability on the Customer Menu Portal.
* **Postconditions:** Menu catalog updated accurately.

---

## 5. Activity Diagram (End-to-End Order Lifecycle)
```mermaid
flowchart TD
    Start([Start]) --> Login[Customer Logs In]
    Login --> Browse[Browse Menu by Category]
    Browse --> CheckAvail{Item Available?}
    CheckAvail -- No --> DisabledMsg[Show Unavailable Badge]
    DisabledMsg --> Browse
    CheckAvail -- Yes --> AddCart[Add / Update Item in Cart]
    AddCart --> More{Continue Shopping?}
    More -- Yes --> Browse
    More -- No --> Checkout[Enter Address & Select Payment]
    Checkout --> PayValid{Payment & Address Valid?}
    PayValid -- No --> Err[Show Validation Error]
    Err --> Checkout
    PayValid -- Yes --> SaveOrder[Create Order: Pending]
    SaveOrder --> AdminPrep[Admin Updates: Preparing]
    AdminPrep --> OutDel[Admin Updates: Out for Delivery]
    OutDel --> Delivered([Order Delivered])
```

---

## 6. Sequence Diagrams & System Sequence Diagrams (SSDs)

### 6.1 System Sequence Diagram (SSD) — Place Order
```mermaid
sequenceDiagram
    actor Customer
    participant System as :OnlineFoodOrderingSystem
    Customer->>System: login(email, password)
    System-->>Customer: authSuccess(sessionToken)
    Customer->>System: browseMenu(category)
    System-->>Customer: menuItemsList
    Customer->>System: addToCart(itemId, quantity)
    System-->>Customer: updatedCart(items, total)
    Customer->>System: checkoutOrder(address, paymentMethod)
    System-->>Customer: orderConfirmation(orderId, status="Pending")
```

### 6.2 Detailed MVC Sequence Diagram — Checkout with Strategy & Observer
```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant View as CustomerPortalView
    participant Ctrl as OrderController
    participant Strategy as PaymentStrategy
    participant OrderModel as Order
    participant Observer as CustomerNotificationObserver

    Customer->>View: Submit Checkout Form
    View->>Ctrl: placeOrder(customer, cart, address, method)
    Ctrl->>Strategy: pay(totalAmount)
    Strategy-->>Ctrl: paymentReceipt(status="PAID")
    Ctrl->>OrderModel: createOrder(customer, items, total)
    OrderModel->>Observer: update(orderId, "Pending")
    Observer-->>View: Push status notification
    Ctrl-->>View: Return Order Confirmation
    View-->>Customer: Display Order Receipt & Live Tracker
```

---

## 7. System Architecture & Applied Patterns
* **Architectural Pattern:** **3-Tier Layered Architecture combined with MVC (Model-View-Controller)**.
  1. **Presentation Tier (View):** Responsive HTML5 + Bootstrap 5 portals (`Customer Portal` & `Admin Dashboard`).
  2. **Application / Logic Tier (Controller + Design Patterns):** Handles routing, validation, business rules, **Strategy Pattern** (payment methods), **Factory Pattern** (menu/user creation), and **Observer Pattern** (live order status notifications).
  3. **Data Tier (Model & Relational DB):** Normalized relational tables (`users`, `categories`, `menu_items`, `carts`, `cart_items`, `orders`, `order_items`, `payments`).

---

## 8. Updated Implementation Class Diagram (MVC + Design Patterns)
```mermaid
classDiagram
    direction TB

    class CustomerPortalView {
        +renderMenu(items, category)
        +renderCart(cart)
        +renderOrders(orders)
    }
    class AdminDashboardView {
        +renderInventory(items)
        +renderAllOrders(orders)
        +renderRevenueReport(transactions)
    }

    class AuthController {
        +register(name, email, pass, phone, address)
        +login(email, pass)
    }
    class MenuController {
        +getMenu(category)
        +addMenuItem(data)
        +toggleAvailability(itemId)
        +deleteMenuItem(itemId)
    }
    class OrderController {
        -paymentStrategy: PaymentStrategy
        +setPaymentStrategy(strategy)
        +placeOrder(customer, cart, address)
        +updateStatus(orderId, newStatus)
        +cancelOrder(orderId)
    }

    class PaymentStrategy {
        <<interface>>
        +pay(amount: float) dict
    }
    class CashPayment {
        +pay(amount: float) dict
    }
    class CardPayment {
        +pay(amount: float) dict
    }
    class WalletPayment {
        +pay(amount: float) dict
    }

    class OrderObserver {
        <<interface>>
        +update(orderId: int, status: str)
    }
    class CustomerNotifier {
        +update(orderId: int, status: str)
    }

    class User {
        +int id
        +str name
        +str email
        +str role
    }
    class MenuItem {
        +int id
        +str name
        +str category
        +float price
        +bool isAvailable
    }
    class Order {
        +int id
        +int customerId
        +float totalAmount
        +str status
        -observers: list
        +attach(observer)
        +setStatus(status)
    }

    PaymentStrategy <|.. CashPayment
    PaymentStrategy <|.. CardPayment
    PaymentStrategy <|.. WalletPayment
    OrderObserver <|.. CustomerNotifier

    CustomerPortalView --> MenuController
    CustomerPortalView --> OrderController
    AdminDashboardView --> MenuController
    AdminDashboardView --> OrderController
    OrderController --> PaymentStrategy
    OrderController --> Order
    MenuController --> MenuItem
    AuthController --> User
    Order o-- OrderObserver
```

---

## 9. Bonus UML Diagrams (Object Diagram & Communication Diagram)

### 9.1 Object Diagram (Runtime Snapshot of Order #101)
```mermaid
flowchart LR
    C1["c1 : User
id = 12
name = 'Ahmed Ali'
role = 'CUSTOMER'"]
    O1["ord101 : Order
id = 101
totalAmount = 27.00
status = 'Preparing'"]
    I1["item1 : MenuItem
id = 1
name = 'Classic Beef Burger'
price = 8.50"]
    P1["pay101 : CardPayment
amount = 27.00
status = 'PAID'"]

    C1 -->|places| O1
    O1 -->|includes qty=2| I1
    O1 -->|settled via| P1
```

### 9.2 Communication Diagram (Order Status Update Flow)
```mermaid
flowchart LR
    Admin((Admin)) -- "1: updateOrderStatus(101, 'Preparing')" --> OC[":OrderController"]
    OC -- "2: setStatus('Preparing')" --> Ord["ord101 : Order"]
    Ord -- "3: notifyObservers()" --> Obs[":CustomerNotifier"]
    Obs -- "4: pushAlert('Order #101 is Preparing')" --> Cust((Customer))
```

---

## 10. System Modules (6 Implemented & Tested Modules)
1. **Module 1 — Authentication & Role Management Module (`AuthController`, `User`)**
2. **Module 2 — Menu Catalog & Seasonal Availability Module (`MenuController`, `MenuItem`)**
3. **Module 3 — Shopping Cart & Pricing Module (`Cart`, `CartItem`)**
4. **Module 4 — Checkout & Payment Strategy Module (`OrderController`, `PaymentStrategy`)**
5. **Module 5 — Live Order Tracking & Observer Notification Module (`Order`, `CustomerNotifier`)**
6. **Module 6 — Admin Inventory, Orders & Revenue Audit Module (`AdminController`)**
