#!/usr/bin/env python3
"""
db_utils.py
Utility module that provides a MySQL connection helper.

Two connection scenarios are documented:
1️⃣ Local MySQL instance (e.g., running on your workstation)
2️⃣ MySQL HeatWave instance accessed via an SSH tunnel

The actual connection parameters are loaded from the .env file using
python‑dotenv for security and flexibility.
"""

import os
from mysql.connector import connect, Error
from dotenv import load_dotenv

# Load environment variables from .env (located in the project root)
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))


def get_connection():
    """
    Returns a MySQL connection object.

    The function reads the following environment variables:
        DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

    Raises:
        mysql.connector.Error: If the connection cannot be established.
    """
    try:
        conn = connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER", "admin"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "ecommerce"),
            autocommit=True,
        )
        return conn
    except Error as e:
        # Re‑raise with a clearer message for the application
        raise RuntimeError(f"Unable to connect to MySQL: {e}") from e


# ----------------------------------------------------------------------
# 📌 CONNECTION EXAMPLES (for developers)
# ----------------------------------------------------------------------
#
# 1️⃣ LOCAL DB
#    If you have MySQL installed locally, ensure the .env file contains the
#    appropriate host/port/user/password for your local instance.
#
#    Example .env entries for a local DB:
#        DB_HOST=127.0.0.1
#        DB_PORT=3306
#        DB_USER=root
#        DB_PASSWORD=your_local_password
#        DB_NAME=ecommerce
#
# 2️⃣ MYSQL HEATWAVE (via SSH tunnel)
#    The HeatWave cluster is not directly reachable; you must create an SSH
#    tunnel that forwards a local port (e.g., 3306) to the remote
#    MySQL endpoint. Use the command below (run in a separate terminal):
#
#    ssh -i /Users/rahulns/Documents/MySSH_Keypair/workshop_ssh-key.key \\
#        -N -L 127.0.0.1:3306:10.0.2.217:3306 \\
#        opc@163.192.197.139 &
#
#    After the tunnel is active, set the .env variables to point to the
#    forwarded address:
#        DB_HOST=127.0.0.1
#        DB_PORT=3306
#        DB_USER=admin
#        DB_PASSWORD=DBadm#n324
#        DB_NAME=ecommerce
#
#    The Flask app will then connect through the tunnel as if it were a
#    local MySQL server.
#
# ----------------------------------------------------------------------