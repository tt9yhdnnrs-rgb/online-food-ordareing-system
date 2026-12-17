# Manual Test Cases & Video Recording Execution Sheet
**Project:** Online Food Ordering System (QuickBite)  
**Course:** Software Engineering (CSC3201) — Phase 2  

| TC ID | Module | Test Title | Preconditions | Test Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Auth & RBAC | Customer Registration & Login | Valid unused email | 1. Open Auth modal/tab<br>2. Register as Customer<br>3. Log in with credentials | Account created and Customer Portal unlocked | Matches expected | Pass |
| TC-02 | Auth & RBAC | Admin Role Access | Admin account active | 1. Switch/Log in as Admin<br>2. Open Admin Dashboard | Admin controls (Menu CRUD, Orders, Revenue) displayed | Matches expected | Pass |
| TC-03 | Menu Catalog | Category Filter & Availability Check | Menu items exist across categories | 1. Select category filter (e.g., Burgers)<br>2. Inspect available vs disabled items | Only matching items shown; disabled items cannot be added | Matches expected | Pass |
| TC-04 | Shopping Cart | Add, Increment, Decrement & Delete Item | Customer logged in | 1. Add item to cart<br>2. Increase qty to 2<br>3. Remove another item | Cart count and total price recalculate accurately | Matches expected | Pass |
| TC-05 | Checkout & Payment | Place Order with Payment Strategy | Cart has >= 1 item & address filled | 1. Select Card/Wallet/Cash<br>2. Enter address<br>3. Click Place Order | Order created (`Pending`), cart cleared, notification shown | Matches expected | Pass |
| TC-06 | Checkout & Payment | Empty Cart Checkout Validation | Cart is empty | 1. Click Place Order with empty cart | System blocks submission and displays warning alert | Matches expected | Pass |
| TC-07 | Order Tracking | Admin Updates Status & Customer Sees Live Update | Order exists in `Pending` | 1. In Admin tab, change order status to `Preparing` then `Out for Delivery`<br>2. Check Customer Orders | Status updates immediately and Observer log triggers | Matches expected | Pass |
| TC-08 | Business Rule | Cancel Order Restriction After Preparing | Order is `Preparing` | 1. Attempt to cancel order as Customer | Cancellation blocked per Business Rule 5.5 | Matches expected | Pass |
| TC-09 | Admin Menu Control | Add New Dish & Toggle Seasonal Availability | Admin logged in | 1. Add new dish in Admin tab<br>2. Toggle availability off<br>3. Check Customer Menu | Dish appears in menu and shows `Out of Season / Unavailable` | Matches expected | Pass |
| TC-10 | Admin Audit | Date Range Transaction Revenue Summation | At least 2 completed orders | 1. Filter transactions by date range in Admin Revenue tab | Matching orders listed and total revenue summed accurately | Matches expected | Pass |
