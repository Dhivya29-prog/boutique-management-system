CREATE DATABASE IF NOT EXISTS boutique_new_db;
USE boutique_new_db;

-- Customer Table
CREATE TABLE IF NOT EXISTS customer (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(20),
    email VARCHAR(100),
    address VARCHAR(255)
) ENGINE=InnoDB;

-- Product Table
CREATE TABLE IF NOT EXISTS product (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    size VARCHAR(20),
    price DECIMAL(10,2),
    stock_quantity INT
) ENGINE=InnoDB;

-- Staff Table
CREATE TABLE IF NOT EXISTS staff (
    staff_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    roll VARCHAR(50),
    phone_number VARCHAR(20),
    salary DECIMAL(10,2)
) ENGINE=InnoDB;

-- Orders Table
CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    staff_id INT,
    order_date DATE,
    total_amount DECIMAL(10,2),
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
    FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
) ENGINE=InnoDB;

-- Order Items Table
CREATE TABLE IF NOT EXISTS order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT,
    price DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES product(product_id)
) ENGINE=InnoDB;

-- Payment Table
CREATE TABLE IF NOT EXISTS payment (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    amount_paid DECIMAL(10,2),
    payment_date DATE,
    payment_mode VARCHAR(50),
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
) ENGINE=InnoDB;

-- Shipping Table
CREATE TABLE IF NOT EXISTS shipping (
    shipment_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    delivery_date DATE,
    tracking_number VARCHAR(50),
    shipping_address VARCHAR(255),
    shipping_cost DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
) ENGINE=InnoDB;

-- ------------------ Sample Data ------------------

-- Customers
INSERT INTO customer (name, phone, email, address) VALUES
('Alice', '1234567890', 'alice@example.com', '123 Maple St'),
('Bob', '9876543210', 'bob@example.com', '456 Oak St');

-- Products
INSERT INTO product (product_name, category, size, price, stock_quantity) VALUES
('T-shirt', 'Clothing', 'M', 299.99, 50),
('Jeans', 'Clothing', 'L', 799.50, 30);

-- Staff
INSERT INTO staff (name, roll, phone_number, salary) VALUES
('John Doe', 'Manager', '1112223333', 50000),
('Jane Smith', 'Assistant', '4445556666', 35000);