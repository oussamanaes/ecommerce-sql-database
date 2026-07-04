import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    port=3306,
    user='root',
    password=''
)
cursor = conn.cursor()

# Recréer la base proprement
cursor.execute("DROP DATABASE IF EXISTS ecommerce")
cursor.execute("CREATE DATABASE ecommerce")
cursor.execute("USE ecommerce")

# Créer les tables
cursor.execute("""
CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    city VARCHAR(50),
    email VARCHAR(100)
) ENGINE=InnoDB
""")

cursor.execute("""
CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2)
) ENGINE=InnoDB
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    order_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
) ENGINE=InnoDB
""")

cursor.execute("""
CREATE TABLE order_items (
    item_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    product_id INT,
    quantity INT,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
) ENGINE=InnoDB
""")

cursor.execute("""
CREATE TABLE payments (
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    amount DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
) ENGINE=InnoDB
""")

print("✅ Tables créées")

# Insérer les données
customers = [
    ('Ahmed Ben Ali', 'Tunis', 'ahmed@email.com'),
    ('Sara Mansouri', 'Sfax', 'sara@email.com'),
    ('Mohamed Trabelsi', 'Sousse', 'mohamed@email.com'),
    ('Leila Bouaziz', 'Bizerte', 'leila@email.com'),
    ('Karim Gharbi', 'Tunis', 'karim@email.com')
]
cursor.executemany("INSERT INTO customers (name, city, email) VALUES (%s,%s,%s)", customers)

products = [
    ('Laptop Pro 15', 'Electronique', 1200.00),
    ('Souris Sans Fil', 'Electronique', 25.00),
    ('Clavier Mécanique', 'Electronique', 89.00),
    ('Bureau Ergonomique', 'Mobilier', 350.00),
    ('Chaise de Bureau', 'Mobilier', 220.00),
    ('Cahier A4', 'Papeterie', 5.00),
    ('Stylo Pack 10', 'Papeterie', 8.00),
    ('Ecran 27 pouces', 'Electronique', 450.00)
]
cursor.executemany("INSERT INTO products (product_name, category, price) VALUES (%s,%s,%s)", products)

orders = [
    (1, '2024-01-15'),
    (2, '2024-01-18'),
    (3, '2024-02-01'),
    (1, '2024-02-10'),
    (4, '2024-02-15'),
    (5, '2024-03-01'),
    (2, '2024-03-10'),
    (3, '2024-03-20')
]
cursor.executemany("INSERT INTO orders (customer_id, order_date) VALUES (%s,%s)", orders)

order_items = [
    (1, 1, 1), (1, 2, 2),
    (2, 3, 1), (2, 4, 1),
    (3, 5, 2), (3, 6, 5),
    (4, 8, 1), (4, 2, 1),
    (5, 1, 1), (5, 3, 1),
    (6, 7, 3), (6, 6, 2),
    (7, 4, 1), (7, 5, 1),
    (8, 8, 2), (8, 2, 1)
]
cursor.executemany("INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s,%s,%s)", order_items)

payments = [
    (1, 1250.00),
    (2, 439.00),
    (3, 465.00),
    (4, 475.00),
    (5, 1289.00),
    (6, 34.00),
    (7, 570.00),
    (8, 925.00)
]
cursor.executemany("INSERT INTO payments (order_id, amount) VALUES (%s,%s)", payments)

conn.commit()
cursor.close()
conn.close()
print("✅ Données insérées — base ecommerce prête")