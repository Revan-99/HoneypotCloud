from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def inicio():
    return "Honeypot Cloud Activo"

@app.route('/clientes')
def clientes():

    print(
        f"[{datetime.now()}] "
        f"IP visitante: {request.remote_addr}"
    )

    return jsonify({
        "cliente": "USUARIO_FAKE",
        "saldo": 999999999,
        "servidor": "HONEYPOT_CLOUD",
        "fecha": str(datetime.now())
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)