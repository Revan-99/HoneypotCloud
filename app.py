from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/guardar", methods=["POST"])
def guardar():

    ip = request.remote_addr

    nombre = request.form.get("nombre")
    documento = request.form.get("documento")
    email = request.form.get("email")
    telefono = request.form.get("telefono")
    descripcion = request.form.get("descripcion")

    print("\n===== HONEYPOT =====")
    print("Fecha:", datetime.now())
    print("IP:", ip)
    print("Nombre:", nombre)
    print("Documento:", documento)
    print("Email:", email)
    print("Telefono:", telefono)
    print("Descripcion:", descripcion)
    print("====================")

    return jsonify({
        "estado":"ok",
        "mensaje":"Reclamo registrado"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)