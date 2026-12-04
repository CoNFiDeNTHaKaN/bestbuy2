# Best Buy 2.0 - Inventory & Store Management System

A Python Object-Oriented Programming (OOP) command-line store and inventory management application built with inheritance, polymorphism, abstract base classes, promotions, properties, and magic methods.

## Features

- Product Types (products.py): Product, NonStockedProduct, LimitedProduct
- Promotions (promotions.py): Abstract Promotion class with PercentDiscount, SecondHalfPrice, ThirdOneFree
- Store Management (store.py): Inventory management, orders, membership check (in), store merging (+)
- Interactive CLI (main.py): Menu-driven interface to list products, check stock, and place orders
- Unit Testing (test_product.py): pytest test suite covering all classes, promotions, and magic methods

## Setup & Usage

1. Install dependencies: pip install -r requirements.txt
2. Run application: python main.py
3. Run tests: pytest
