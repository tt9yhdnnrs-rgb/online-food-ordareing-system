# Project Poster Content (Print-Ready Structure — A1 / A0 Layout)
**Title:** QuickBite — Online Food Ordering System  
**Course:** Software Engineering (CSC3201) | Egyptian Chinese University (ECU)  

---

## 1. Project Overview
**QuickBite** is a full-featured, responsive web-based **Online Food Ordering System** designed using **MVC Architecture** and **Object-Oriented Design Patterns**. It connects customers with restaurant menus for seamless browsing, cart management, multi-method checkout, and real-time order tracking, while equipping administrators with live menu, order, and revenue management tools.

## 2. Problem Statement
Traditional phone and walk-in food ordering suffers from order miscommunication, manual billing errors, lack of real-time order visibility for customers, and inefficient inventory/revenue tracking for restaurant administrators. QuickBite eliminates these bottlenecks through an automated, validated, and auditable digital workflow.

## 3. System Architecture
* **3-Tier Layered MVC Architecture:**
  * **Presentation Layer (View):** Responsive HTML5, CSS3, and Bootstrap 5 interfaces (Customer Portal & Admin Dashboard).
  * **Business Logic Layer (Controller & Patterns):** Modular controllers implementing **Strategy Pattern** (Cash, Card, Wallet payments), **Observer Pattern** (live status notifications), and **Factory Pattern** (menu item creation).
  * **Data Layer (Model & SQL Schema):** Normalized relational schema (`users`, `categories`, `menu_items`, `carts`, `orders`, `order_items`, `payments`).

## 4. Technology Stack
* **Frontend:** HTML5, CSS3, Bootstrap 5.3, Vanilla JavaScript (ES6+)
* **Backend & Architecture:** Python 3 (MVC Modular Structure + OOP Design Patterns)
* **Database:** Relational SQL Schema (MySQL / SQLite compatible)
* **Project Management & Version Control:** Jira (Scrum Sprints & Issues) & GitHub

## 5. Key Features
* **Role-Based Access Control (RBAC):** Dedicated portals for Customers and Administrators.
* **Categorized Menu & Seasonal Toggle:** Real-time filtering and instant seasonal enable/disable controls.
* **Smart Shopping Cart:** Live quantity updates, item removal, delivery fee calculation, and validation rules.
* **Flexible Checkout:** Pluggable payment strategies (`Cash on Delivery`, `Credit/Debit Card`, `Mobile Wallet`).
* **Live Order Tracking & Business Rules:** End-to-end status lifecycle (`Pending` -> `Preparing` -> `Out for Delivery` -> `Delivered`) with cancellation lock once preparation starts.
* **Admin Revenue & Transaction Audit:** Date-range filtering with automated revenue summation.

## 6. System Screenshots (Placeholders to Insert Your Captured Screens)
* `[Screenshot 1: Customer Menu & Category Filtering View]`
* `[Screenshot 2: Shopping Cart & Multi-Payment Checkout View]`
* `[Screenshot 3: Live Order Tracking & Observer Notification Alert]`
* `[Screenshot 4: Admin Dashboard — Menu Control, Order Status & Revenue Audit]`
