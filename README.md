# Supply Chain Management System

A web-based system built with **Django** that streamlines the flow of goods, information, and finances across the supply chain.

---

## 🚀 Tech Stack
- **Backend:** Django (Python)
- **Database:** SQLite / MySQL (your choice)
- **Frontend:** HTML, CSS, Bootstrap
- **Authentication:** Django Auth
- **Hosting:** (optional) Render / PythonAnywhere / Railway

---

## ⚙️ Features
- 📦 Product and inventory management  
- 🚚 Supplier and distributor tracking  
- 📊 Order processing and delivery status  
- 🔐 Role-based user access (Admin, Supplier, Distributor, Customer)  
- 🧾 Transaction and reporting dashboard  

---

## 🧭 Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-Nihal-das/SupplyChainManagement.git
cd SupplyChainManagement


2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

3. Install dependencies
pip install -r requirements.txt

4. Run migrations
python manage.py makemigrations
python manage.py migrate

5. Create a superuser
python manage.py createsuperuser

6. Run the server
python manage.py runserver


Then open: http://localhost:8000

🧱 Project Structure
SupplyChainManagement/
├── scm/                 # Main project (settings, URLs)
├── inventory/           # App handling products, suppliers, etc.
├── orders/              # App handling order workflow
├── templates/           # HTML templates
├── static/              # CSS, JS, and images
└── manage.py

🧠 Future Improvements

Integrate REST API using Django REST Framework

Add dashboard analytics (charts, KPIs)

Connect to external supplier APIs

Role-based dashboards with real-time updates

💡 Credits

Developed by NIHAL — Django Developer & MCA Student

“Efficiency is built, not found — line by line.”
