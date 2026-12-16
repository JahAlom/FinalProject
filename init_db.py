import sqlite3
import json

connection = sqlite3.connect("db.sqlite")
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

#Customers Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
	id INTEGER PRIMARY KEY,
	name CHAR(64) NOT NULL,
	phone CHAR(10) NOT NULL
);
""")

#Items Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS items(
	id INTEGER PRIMARY KEY,
	name CHAR(64) NOT NULL,
	price REAL NOT NULL
);
""")

#Orders Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
	id INTEGER PRIMARY KEY,
	timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	cust_id INT NOT NULL,
    notes TEXT,
    FOREIGN KEY(cust_id) REFERENCES customers(id)
);
""")

#Item_List Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS item_list(
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,
    FOREIGN KEY(order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY(item_id) REFERENCES items(id)
);
""")

with open('example_orders.json') as file_object:
    example_orders = json.load(file_object)

for order in example_orders:
    name = order['name']
    phone = order['phone']

    #Customer being retrieved
    cursor.execute('SELECT id FROM customers WHERE name=? AND phone=?;', (name, phone))
    customer = cursor.fetchone()

    if customer == None:
        print(name, phone)
        cursor.execute('INSERT INTO customers (name, phone) VALUES (?, ?);', (name, phone))
        cust_id = cursor.lastrowid
    else:
        cust_id = customer[0]

    #Order being inserted
    timestamp = order['timestamp']
    notes = order['notes']

    cursor.execute('INSERT INTO orders (timestamp, cust_id, notes) VALUES (?, ?, ?);', (timestamp, cust_id, notes))
    order_id = cursor.lastrowid

    for item in order['items']:
        item_name = item['name']
        price = item['price']

        #Items being retrieved
        cursor.execute('SELECT id FROM items WHERE name=?;', (item_name,))
        existing_item = cursor.fetchone()

        if existing_item == None:
            print(item_name, price)
            cursor.execute('INSERT INTO items (name, price) VALUES (?, ?);', (item_name, price))
            item_id = cursor.lastrowid
        else:
            item_id = existing_item[0]

        #Item to Order connection
        cursor.execute('INSERT INTO item_list (order_id, item_id) VALUES (?, ?);', (order_id, item_id))


connection.commit()
connection.close()
