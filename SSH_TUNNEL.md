# SSH Tunnel for MySQL HeatWave

The MySQL HeatWave instance resides behind a private network and cannot be accessed directly from your local machine.  
Create an SSH tunnel that forwards a **local port** to the remote MySQL endpoint.

## Command (run in a separate terminal)

```bash
ssh -i /Users/rahulns/Documents/MySSH_Keypair/workshop_ssh-key.key \
    -N -L 127.0.0.1:3306:10.0.2.217:3306 \
    opc@163.192.197.139 &
```

### Explanation
- `-i /Users/rahulns/Documents/MySSH_Keypair/workshop_ssh-key.key` – path to the private SSH key.
- `-N` – do not execute a remote command (tunnel only).
- `-L 127.0.0.1:3306:10.0.2.217:3306` – forward **local** `127.0.0.1:3306` to **remote** `10.0.2.217:3306`.
- `opc@163.192.197.139` – SSH user and jump‑host IP.
- `&` – run the tunnel in the background.

After the tunnel is active, the Flask app (and any MySQL client) can connect to `localhost:3306` using the credentials defined in `ecommerce_app/.env`:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=admin
DB_PASSWORD=DBadm#n324
DB_NAME=ecommerce
```

**Tip:** Verify the tunnel with:

```bash
mysql -h 127.0.0.1 -P 3306 -u admin -pDBadm#n324 ecommerce
```

If the connection succeeds, you are ready to run the Flask application.  

When you later move the app to a cloud VM, replace the tunnel with the VM’s direct network access to the HeatWave endpoint and adjust the `.env` values accordingly.