# ElectroShop – Flask E‑commerce Demo

A minimal production‑ready e‑commerce web app for electronics built with **Flask**, **MySQL (HeatWave)**, and **Bootstrap 5**.  
No cart system – each “Buy Now” creates an instantaneous order.

## Table of Contents
1. [Prerequisites](#prerequisites)  
2. [Project Setup](#project-setup)  
3. [Database Initialization](#database-initialization)  
4. [Running the Application](#running-the-application)  
5. [SSH Tunnel for HeatWave](#ssh-tunnel-for-heatwave)  
6. [Folder Overview](#folder-overview)  
7. [Future Cloud Deployment](#future-cloud-deployment)  

---

### Prerequisites
- macOS (or Linux) with **Python 3.11+** installed  
- **MySQL client** (`mysql`) available in PATH  
- **Git** (optional, for cloning)  
- Internet access to fetch Bootstrap CDN assets  

### Project Setup
```bash
# 1️⃣ Clone (if you haven't already)
git clone <repo‑url> ecommerce_app
cd ecommerce_app

# 2️⃣ Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # zsh/bash

# 3️⃣ Install Python dependencies
pip install -r requirements.txt
```

### Database Initialization
1. **Start the SSH tunnel** (see section below) so you can reach the HeatWave endpoint locally on `127.0.0.1:3306`.
2. Load the schema and seed data:

```bash
# Load tables
mysql -h 127.0.0.1 -P 3306 -u admin -pDBadm#n324 < schema.sql

# Load seed data (30 products, users, orders, etc.)
mysql -h 127.0.0.1 -P 3306 -u admin -pDBadm#n324 < seed_data.sql
```

> **Note:** The passwords contain a special character (`#`). The command above works because the password is passed directly after `-p` without a space.

### Running the Application
```bash
# Ensure the virtual environment is active
source venv/bin/activate

# Export Flask env vars (optional)
export FLASK_APP=app.py
export FLASK_ENV=development   # enables debug mode

# Run
flask run
```
Open a browser and navigate to `http://127.0.0.1:5000/`.

### SSH Tunnel for HeatWave
The HeatWave instance lives behind a private network. Use the following command **in a separate terminal** to forward the remote MySQL port to your local machine:

```bash
ssh -i /Users/rahulns/Documents/MySSH_Keypair/workshop_ssh-key.key \
    -N -L 127.0.0.1:3306:10.0.2.217:3306 \
    opc@163.192.197.139 &
```

- `-i` – path to the provided SSH key.  
- `-N` – do not execute a remote command (tunnel only).  
- `-L` – local port forwarding.  

Keep this terminal open while the Flask app runs. When you later move the app to a cloud VM, replace the tunnel with direct network access and adjust `.env` accordingly.

### Folder Overview
```
ecommerce_app/
│   app.py                 # Flask app entry point
│   db_utils.py           # MySQL connection helper
│   .env                   # DB credentials (auto‑loaded)
│   requirements.txt
│   schema.sql
│   seed_data.sql
│   SSH_TUNNEL.md          # Tunnel command & explanation
│   README.md
│
├── routes/                # Blueprint modules
│   ├── __init__.py
│   ├── auth.py
│   ├── products.py
│   ├── orders.py
│   └── feedback.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
└── templates/
    ├── base.html
    ├── home.html
    ├── login.html
    ├── product_detail.html
    ├── orders.html
    └── feedback.html
```

### Future Cloud Deployment
When deploying to a VM or container:
1. Install MySQL client libraries and Python.  
2. Copy the entire `ecommerce_app/` directory.  
3. Adjust `.env` to point at the **public** HeatWave endpoint (no tunnel needed).  
4. Run the same `pip install -r requirements.txt` and start the Flask app (or use a WSGI server like Gunicorn).  

---

Enjoy browsing the catalog and placing instant orders!