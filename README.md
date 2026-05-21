# Premium BD E-Commerce Platform

A full-featured, localized e-commerce web application built with Django. This platform is specifically tailored for the Bangladesh (BD) market, featuring local payment gateways (bKash, Nagad), dynamic shipping calculations based on Division, and a modern, premium "glassmorphism" user interface.

## 🚀 Features

*   **Modern Glassmorphism UI:** A sleek, premium design featuring translucent cards, mesh gradient backgrounds, smooth hover effects, and slide-up animations.
*   **Dynamic Shopping Cart:** Full session-backed shopping cart allowing users to add multiple items, adjust quantities, and calculate totals dynamically.
*   **Localized Checkout Flow (BD):**
    *   Dynamic shipping calculation (e.g., ৳60 inside Dhaka, ৳120 outside Dhaka).
    *   Built-in manual payment verification for **bKash** and **Nagad** (requires TrxID input).
    *   Cash on Delivery (COD) support.
*   **Order Management System:**
    *   **Customers:** Dedicated "My Orders" dashboard with status tracking badges (Pending, Processing, Shipped, Delivered).
    *   **Admins:** Centralized "Manage Orders" dashboard to oversee incoming orders, view customer contact numbers, and track revenue.
*   **Product & Category Management:** Admins can seamlessly add, edit, and delete product categories and individual products with image uploads.
*   **Role-Based Authentication:** Secure login and registration flows handling separate `Admin` and `Customer` user types.

## 🛠️ Technology Stack

*   **Backend:** Python 3, Django 6.x
*   **Database:** SQLite (Default, easy to upgrade to PostgreSQL)
*   **Frontend:** HTML5, CSS3 (Custom Glassmorphism styling), Bootstrap 5, FontAwesome Icons, Google Fonts (Inter & Outfit)
*   **Forms:** Django Crispy Forms (`crispy_bootstrap5`)

## ⚙️ Installation & Setup

Follow these steps to get the project running on your local machine.

### Prerequisites
*   Python 3.10+
*   pip (Python package installer)

### 1. Clone the repository (if applicable)
Navigate to your desired folder and open a terminal.

### 2. Create a Virtual Environment (Recommended)
```powershell
python -m venv env
.\env\Scripts\activate
```

### 3. Install Dependencies
Make sure you are in the directory containing `requirements.txt`.
```powershell
pip install -r requirements.txt
```

### 4. Setup the Database
Navigate into the inner project directory where `manage.py` is located.
```powershell
cd ecommerce_project
python manage.py makemigrations
python manage.py migrate
```

### 5. Create an Admin Superuser (Optional but recommended)
To access the Django admin panel and have full control:
```powershell
python manage.py createsuperuser
```

### 6. Run the Development Server
```powershell
python manage.py runserver
```

### 7. Access the Application
Open your web browser and navigate to:
[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---
*Built with ❤️ for Bangladesh E-Commerce.*
