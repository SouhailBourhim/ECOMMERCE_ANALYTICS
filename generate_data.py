import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

#customers
customers = pd.DataFrame({
    'customer_id': range(1, 101),
    'name': [f'Customer {i}' for i in range(1, 101)],
    'city': random.choices(["Casablanca", "Rabat", "Fes", "Marrakech", "Tangier"], k=100),
    'segment': random.choices(["Retail", "Wholesale", "Online"], k=100),
    'created_at': [datetime.now() - timedelta(days=random.randint(0, 365)) for _ in range(100)]
})

#products
products = pd.DataFrame({
    'product_id': range(1, 51),
    'name': [f'Product {i}' for i in range(1, 51)],
    'category': random.choices(["Electronics", "Clothing", "Food", "Home", "Sports"], k=50),
    'price': [round(random.uniform(10, 500), 2) for _ in range(50)]
})

#orders
orders = pd.DataFrame({
    'order_id': range(1, 501),
    'customer_id': random.choices(customers['customer_id'], k=500),
    'product_id': random.choices(products['product_id'], k=500),
    'quantity': [random.randint(1, 10) for _ in range(500)],
    'order_date': [datetime.now() - timedelta(days=random.randint(0, 365)) for _ in range(500)],
    'status': random.choices(["Pending", "Shipped", "Delivered", "Cancelled"], k=500)
})

customers.to_csv("data/raw/customers.csv", index=False)
products.to_csv("data/raw/products.csv", index=False)
orders.to_csv("data/raw/orders.csv", index=False)

print("Data generation completed and saved to 'data/raw/' directory.")