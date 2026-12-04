from flask import Flask, redirect, render_template, url_for
from modelo.conexion.conexiondb import ConexionBD

app = Flask(__name__)


def renderizar_inicio():
    conexion_bd = ConexionBD()
    if not conexion_bd.conectar():
        return (
            render_template(
                "errorbd.html",
                titulo="Sin conexión",
                mensaje="No se pudo conectar a la base de datos.",
            ),
            503,
        )

    conexion_bd.desconectar()
    return render_template(
        "index.html",
        titulo="Flask",
        mensaje="Bienvenido a la website de UDL-ICO",
    )


@app.route("/")
def home():
    return renderizar_inicio()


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
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=5050)
