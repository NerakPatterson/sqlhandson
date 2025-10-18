Overview
This project demonstrates how to create and manage a relational database using Python and SQLAlchemy. It includes table definitions, relationships, CRUD operations, and bonus queries — all built with SQLite for simplicity.

Objectives
Define relational tables using SQLAlchemy ORM
Establish one-to-many relationships between users, products, and orders
Perform basic CRUD operations (Create, Read, Update, Delete)
Execute bonus queries for filtering and aggregation
Practice modular Python design for scalable backend logic

Technologies Used
Python 3.x
SQLAlchemy
SQLite (shop.db)

File Structure
Code
ecommerce_api/
├── app.py               # Main script with all steps completed
├── shop.db              # SQLite database (auto-generated)
├── README.md            # Project documentation

Setup Instructions
Clone or download the project folder
Create a virtual environment (optional but recommended):

bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
Install dependencies:

bash
pip install SQLAlchemy
Run the script:

bash
python app.py

Features
Tables Defined
User: id, name, email
Product: id, name, price
Order: id, user_id, product_id, quantity, status (shipped or not)

CRUD Operations
Insert users, products, and orders
Query all users, products, and orders
Update product price
Delete user by ID

Filter orders by shipment status (status=False)

Count total orders per user using SQL aggregation