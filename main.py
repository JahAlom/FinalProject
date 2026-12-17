"""REST API Final Project to test Customers, Items, and Orders."""
#Jahurul Alom
#IS_601 Final Project

#sqllite3 being imported and API being created and initialized as well as exceptions being created
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

#Connection to database created
connection = sqlite3.connect("db.sqlite", check_same_thread=False)
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

#Customers structure
class Customer(BaseModel):
    """Showcases a Customer's name and phone number."""

    name: str
    phone: str

#Customers

#Get Customer Endpoint (Used to retrieve a customer info JSON structure)
@app.get("/customers/{id}")
async def get_customer(id: int):
    """Used to retrieved customer info with ID"""
    cursor.execute('SELECT id, name, phone FROM customers WHERE id=?;', (id,))
    customer = cursor.fetchone()

    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    return {
        "id": customer[0],
        "name": customer[1],
        "phone": customer[2]
    }

#Post Customer Endpoint (Used to create a customer)
@app.post("/customers")
async def post_customer(customer: Customer):
    """Used to create customer info"""
    cursor.execute('INSERT INTO customers (name, phone) VALUES (?, ?);',
                   (customer.name, customer.phone))
    customer_id = cursor.lastrowid
    connection.commit()

    return {
        "id": customer_id,
        "name": customer.name,
        "phone": customer.phone
    }

#Put Customer Endpoint (Used to update a customer)
@app.put("/customers/{id}")
async def put_customer(id: int, customer: Customer):
    """Used to update customer info"""
    cursor.execute('UPDATE customers SET name=?, phone=? WHERE id=?;',
                   (customer.name, customer.phone, id))

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Customer not found")

    connection.commit()

    return {
        "id": id,
        "name": customer.name,
        "phone": customer.phone
    }

#Delete Customer Endpoint (Used to delete a customer)
@app.delete("/customers/{id}")
async def delete_customer(id: int):
    """Used to delete customer info"""
    try:
        cursor.execute('DELETE FROM customers WHERE id=?;', (id,))

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Customer not found")

        connection.commit()
        return {"message": f"Customer {id} was deleted"}

    except sqlite3.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=409, detail="Customer has existing orders")

#Items structure
class Item(BaseModel):
    """Showcases an Item's name and price."""

    name: str
    price: float

#Items

#Get Item Endpoint (Used to retrieve a item info JSON structure)
@app.get("/items/{id}")
async def get_item(id: int):
    """Used to retrieved item info"""
    cursor.execute('SELECT id, name, price FROM items WHERE id=?;', (id,))
    item = cursor.fetchone()

    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return {
        "id": item[0],
        "name": item[1],
        "price": item[2]
    }

#Post Item Endpoint (Used to create an item)
@app.post("/items")
async def post_item(item: Item):
    """Used to create an item"""
    cursor.execute('INSERT INTO items (name, price) VALUES (?, ?);', (item.name, item.price))
    item_id = cursor.lastrowid
    connection.commit()

    return {
        "id": item_id,
        "name": item.name,
        "price": item.price
    }

#Put Item Endpoint (Used to update an item)
@app.put("/items/{id}")
async def put_item(id: int, item: Item):
    """Used to update an item"""
    cursor.execute('UPDATE items SET name=?, price=? WHERE id=?;', (item.name, item.price, id))

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Item not found")

    connection.commit()

    return {
        "id": id,
        "name": item.name,
        "price": item.price
    }

#Delete Item Endpoint (Used to delete an item)
@app.delete("/items/{id}")
async def delete_item(id: int):
    """Used to delete an item"""
    try:
        cursor.execute('DELETE FROM items WHERE id=?;', (id,))

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Item not found")

        connection.commit()
        return {"message": f"Item {id} was deleted"}

    except sqlite3.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=409, detail="Item is a part of an already existing order")

#Orders structure
class Order(BaseModel):
    """Showcases an Customers Order and the items inside."""

    timestamp: int
    cust_id: int
    notes: str
    items: list[int]

#Orders

#Get Order Endpoint (Used to retrieve an order)
@app.get("/orders/{id}")
async def get_order(id: int):
    """Used to retrieved order info"""
    cursor.execute('SELECT id, timestamp, cust_id, notes FROM orders WHERE id=?;', (id,))
    order = cursor.fetchone()

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    cursor.execute('SELECT item_id FROM item_list WHERE order_id=?;', (id,))
    items = cursor.fetchall()

    return {
        "id": order[0],
        "timestamp": order[1],
        "cust_id": order[2],
        "notes": order[3],
        "items": [item[0] for item in items]
    }

#Post Order Endpoint (Used to create an order)
@app.post("/orders")
async def post_order(order: Order):
    """Used to create an order"""
    try:
        cursor.execute('INSERT INTO orders (timestamp, cust_id, notes) VALUES (?, ?, ?);',
                       (order.timestamp, order.cust_id, order.notes))
        order_id = cursor.lastrowid

        for item_id in order.items:
            cursor.execute('INSERT INTO item_list (order_id, item_id) VALUES (?, ?);',
                           (order_id, item_id))

        connection.commit()

        return {
            "id": order_id,
            "timestamp": order.timestamp,
            "cust_id": order.cust_id,
            "notes": order.notes,
            "items": order.items
        }

    except sqlite3.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, detail="Invalid customer/item ID")

#Put Order Endpoint (Used to update an order)
@app.put("/orders/{id}")
async def put_order(id: int, order: Order):
    """Used to update an order"""
    try:
        cursor.execute('UPDATE orders SET timestamp=?, cust_id=?, notes=? WHERE id=?;',
                       (order.timestamp, order.cust_id, order.notes, id))

        if cursor.rowcount == 0:
            connection.rollback()
            raise HTTPException(status_code=404, detail="Order not found")

        cursor.execute('DELETE FROM item_list WHERE order_id=?;', (id,))

        for item_id in order.items:
            cursor.execute('INSERT INTO item_list (order_id, item_id) VALUES (?, ?);',
                           (id, item_id))

        connection.commit()

        return {
            "id": id,
            "timestamp": order.timestamp,
            "cust_id": order.cust_id,
            "notes": order.notes,
            "items": order.items
        }

    except sqlite3.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, detail="Invalid customer/item ID")

#Delete Order Endpoint (Used to delete an order)
@app.delete("/orders/{id}")
async def delete_order(id: int):
    """Used to delete an order"""
    cursor.execute('DELETE FROM orders WHERE id=?;', (id,))

    if cursor.rowcount == 0:
        connection.rollback()
        raise HTTPException(status_code=404, detail="Order not found")

    connection.commit()
    return {"message": f"Order {id} was deleted"}
