# Supermarket-billing-system
Developed a Python-based Supermarket Billing System to manage product details, calculate total costs, and generate organized customer bills.
# **Supermarket Billing System – Step-by-Step Notes**

**Project:** Supermarket Billing System\
**Programming Language:** Python

### **1. Project Overview**

The Supermarket Billing System is a Python program designed to generate customer bills by collecting product details, calculating prices, and displaying the final amount.

### **2. Step-by-Step Working**

**Step 1: Start the Program**

- Run the Python program.
- Display the supermarket billing system heading.

**Step 2: Enter Product Details**

- Enter the product name.
- Enter the quantity.
- Enter the price per item.

**Step 3: Calculate Product Cost**

\- Multiply the quantity by the price per item.

Formula:

\\[ \text{Total} = \text{Quantity} \times \text{Price} \\]

**Step 4: Add Products**

- Allow multiple products to be entered.
- Combine repeated products when applicable.
- Calculate their respective costs.

**Step 5: Calculate Final Bill**

- Add the costs of all products.
- Generate the final payable amount.

**Step 6: Display the Bill**

- Display the product names.
- Show quantities and prices.
- Display the total amount in INR (₹).

### **3. Python Concepts Used**

| Concept                | Purpose                      |
| ---------------------- | ---------------------------- |
| Variables              | Store product details        |
| Input                  | Collect customer information |
| Loops                  | Process multiple products    |
| Conditional statements | Handle repeated products     |
| Lists / Dictionaries   | Organize product data        |
| Arithmetic operators   | Calculate costs              |
| Decimal module         | Handle currency calculations |

### **4. Expected Output**

```
====== SUPERMARKET BILL ======

Product: Milk
Quantity: 2
Price: ₹30

Product: Bread
Quantity: 1
Price: ₹40

------------------------------
Milk       ₹60
Bread      ₹40
------------------------------
Total:    ₹100
==============================
```

### **5. Project Outcome**

Successfully developed a basic supermarket billing application using Python. The project demonstrates product management, user input handling, arithmetic calculations, and bill generation.

### **6. Future Improvements**

1. Add GST calculation.
2. Add discount functionality.
3. Create a graphical user interface (GUI).
4. Save bills as PDF files.
5. Store product details in a database.
