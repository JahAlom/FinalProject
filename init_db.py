import sqlite3
import json

connection = sqlite3.connect("dosa.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
	id INTEGER PRIMARY KEY,
	name CHAR(64) NOT NULL,
	phone CHAR(10) NOT NULL
);
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS items(
	id INTEGER PRIMARY KEY,
	name CHAR(64) NOT NULL,
	price REAL NOT NULL
);
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
	id INTEGER PRIMARY KEY,
	timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	cust_id INT NOT NULL,
    notes TEXT
);
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS item_list(
    order_id NOT NULL,
    item_id NOT NULL,
    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(item_id) REFERENCES items(id)
);
""")

with open('example_orders.json') as file_object:
    example_orders = json.load(file_object)

for order in example_orders:
    name = order['name']
    phone = order['phone']
    cursor.execute('SELECT id FROM customers WHERE name=? AND phone=?;', (name, phone))
    if cursor.fetchone() == None:
        print(name, phone)
        cursor.execute('INSERT INTO customers (name, phone) VALUES (?, ?);', (name, phone))
    for item in order['items']:
        item_name = item['name']
        price = item['price']
        cursor.execute('SELECT id FROM items WHERE name=?;', (item_name,))
        if cursor.fetchone() == None:
            print(item_name, price)
            cursor.execute('INSERT INTO items (name, price) VALUES (?, ?);', (item_name, price))

connection.commit()
connection.close()