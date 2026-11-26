# Nursery Stock and Orders — Phase 1

A small procedural Python program for a nursery. It uses sample data and in-memory dictionaries/lists, so no institutional records or live services are needed.

## Core operations
1. View/add plant stock using `stock_id`, `batch_id`, `variety`, `size`, and `quantity`.
2. Create an order using `order_id`, `customer_name`, `stock_id`, and `quantity`; it reserves available quantity.
3. View a pickup list for staff preparation.

## Run in VS Code
Open this folder, then run:

```bash
python3 main.py
```

This phase intentionally has no database. Later phases can move the same data and operations into classes, add stronger validation/tests, and finally connect the classes to MongoDB and Flask.
