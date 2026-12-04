# 3D Printed Controller Stands
A full-stack demo website built for custom 3D-printed gaming controller stands as my final project for Harvard's CS50x. The site showcases stand models, colors, and details in one place while providing user accounts, a persistent shopping cart, and order history when running locally.

* **Video Demo:** https://youtu.be/k-0UKOnAfkQ
## Features

* **Product Catalog & Details:** Browse available 3D-printed controller stands with descriptions, pricing, and color options, and add items directly to the shopping cart.
* **User Accounts & Authentication:** Register for a new account, log in, change passwords, and maintain private sessions with hashed passwords.
* **Shopping Cart & Order History:** Add or remove items in the cart, place orders, and view past purchases stored per user in SQLite.

## Tech Stack

* **Backend:** Python, Flask, Flask-Session, Werkzeug
* **Database:** SQLite (`users` and `transactions` tables linked via user ID)
* **Frontend:** HTML, CSS

## Project Structure

Website-using-Flask/
├── app.py              # Main Flask application: routes, sessions, auth, cart & order logic, SQLite queries
├── helpers.py          # Helper functions (login_required decorator, apology error renderer)
├── project.db          # For user and transaction data
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes local virtual environments, sessions, and database files
├── static/
│   ├── styles.css      # Light cream & black theme styling, product cards, forms, and tables
│   └── images/         # Frontpage inspiration image and photos of the 3D-printed controller stands
└── templates/
    ├── layout.html     # Base HTML template with title, CSS link, conditional navbar, and footer
    ├── index.html      # Home page with intro, order process links, catalog links, and feature photo
    ├── catalog.html    # Full catalog of controller stands with add-to-cart actions
    ├── login.html      # User login page
    ├── register.html   # New account registration page
    ├── cart.html       # Shopping cart view with item removal and checkout
    └── history.html    # User order history pulled from SQLite

For privacy and repository cleanliness, the local SQLite database file (project.db) and flask_session/ directory are excluded.
