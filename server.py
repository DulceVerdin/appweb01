import logging

from conexionbd import ConexionBD
from flask import Flask, redirect, render_template, url_for

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)


def renderizar_inicio():
    conexion_bd = ConexionBD()
    try:
        if not conexion_bd.conectar():
            return redirect(url_for("verificar_conexion"))

        return render_template(
            "index.html",
            titulo="Prueba de conexión",
            mensaje="Estamos probando la conexión a bases de datos desde Flask",
            estado_conexion="Conexión activa",
        )
    finally:
        conexion_bd.desconectar()


@app.route("/")
def home():
    return renderizar_inicio()


@app.route("/verificar-conexion")
def verificar_conexion():
    return render_template(
        "verificar_conexion.html",
        titulo="Sin conexión",
        estado_conexion="Desconectado",
    )


@app.route("/servicios")
def servicios():
    return render_template("servicios.html")


@app.route("/contacto")
def contacto():
    return render_template("contacto.html")


@app.route("/productos")
def productos():
    return render_template("productos.html")


@app.route("/conectar_bd", methods=["POST"])
def conectar_bd():
    conexion_bd = ConexionBD()
    try:
        if conexion_bd.conectar():
            return redirect(url_for("home"))
        return redirect(url_for("verificar_conexion"))
    finally:
        conexion_bd.desconectar()


if __name__ == "__main__":
    app.run(debug=True, port=5050)
