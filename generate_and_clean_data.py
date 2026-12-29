import pandas as pd
import numpy as np

np.random.seed(42)

# 1. Products Table (120 SKUs)
categories = ['Submersible Pumps', 'Motors', 'Spare Parts', 'Control Panels', 'Pipes & Cables']
products = pd.DataFrame({
    'product_id': [f'SKU-{i:03d}' for i in range(1, 121)],
    'product_name': [f'{np.random.choice(categories)} Model-{i}' for i in range(1, 121)],
    'category': np.random.choice(categories, 120),
    'unit_cost': np.random.randint(400, 12000, 120),
    'selling_price': lambda df: (df['unit_cost'] * np.random.uniform(1.15, 1.38, 120)).round(2),
    'gst_rate': np.random.choice([12, 18], 120, p=[0.4, 0.6]),
    'reorder_level': np.random.randint(15, 50, 120)
})
products['selling_price'] = (products['unit_cost'] * np.random.uniform(1.15, 1.38, 120)).round(2)

# 2. Dealers Table (50 regional dealers)
cities = ['Samana', 'Patiala', 'Ludhiana', 'Mohali', 'Ambala', 'Rajpura', 'Sangrur']
dealers = pd.DataFrame({
    'dealer_id': [f'DLR-{i:03d}' for i in range(1, 51)],
    'dealer_name': [f'{city} Hardware & Pumps {i}' for i, city in zip(range(1, 51), np.random.choice(cities, 50))],
    'city': np.random.choice(cities, 50),
    'credit_limit': np.random.choice([100000, 200000, 350000, 500000], 50)
})

# 3. Orders Table (15,000+ rows over 2 years)
n_orders = 15200
dates = pd.date_range(start='2024-01-01', end='2025-12-31', freq='D')
orders = pd.DataFrame({
    'order_id': [f'ORD-{i:06d}' for i in range(1, n_orders + 1)],
    'order_date': np.random.choice(dates, n_orders),
    'dealer_id': np.random.choice(dealers['dealer_id'], n_orders),
    'product_id': np.random.choice(products['product_id'], n_orders),
    'quantity': np.random.randint(1, 20, n_orders),
    'payment_status': np.random.choice(['Paid', 'Pending', 'Overdue'], n_orders, p=[0.70, 0.18, 0.12]),
    'days_pending': np.where(np.random.rand(n_orders) > 0.7, np.random.randint(5, 110, n_orders), 0)
})

# Merge pricing & simulate GST
orders = orders.merge(products[['product_id', 'selling_price', 'unit_cost', 'gst_rate']], on='product_id', how='left')
orders['subtotal'] = (orders['quantity'] * orders['selling_price']).round(2)
orders['gst_amount'] = (orders['subtotal'] * orders['gst_rate'] / 100).round(2)
orders['total_amount'] = (orders['subtotal'] + orders['gst_amount']).round(2)

# Clean data step (drop duplicates & missing dates)
orders = orders.drop_duplicates(subset=['order_id']).dropna(subset=['order_date'])
orders = orders[['order_id', 'order_date', 'dealer_id', 'product_id', 'quantity', 'subtotal', 'gst_amount', 'total_amount', 'payment_status', 'days_pending']]

# 4. Inventory Table
inventory = pd.DataFrame({
    'product_id': products['product_id'],
    'current_stock': np.random.randint(0, 120, 120),
    'last_sold_date': np.random.choice(pd.date_range('2025-07-01', '2025-12-31'), 120)
})

# Export CSVs
products.to_csv('products.csv', index=False)
dealers.to_csv('dealers.csv', index=False)
orders.to_csv('orders.csv', index=False)
inventory.to_csv('inventory.csv', index=False)

print(f"Generated {len(orders)} cleaned orders, {len(products)} SKUs, and {len(dealers)} dealers.")
