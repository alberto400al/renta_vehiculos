from flask import Blueprint, request
from flask import render_template
from database import mysql
from werkzeug.security import generate_password_hash, check_password_hash


acceso = Blueprint("acceso",__name__)

@acceso.route("/")
def inicio():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM usuarios")
    total = cursor.fetchone()
    cursor.close()
    return render_template("acceso/index.html",total_usuarios=total[0])


@acceso.route("/registro", methods=["GET", "POST"])
def registro():
    mensaje = ""
    tipo_mensaje = ""

    if request.method == "POST":
        cedula = request.form["cedula"]
        nombres = request.form["nombres"]
        apellidos = request.form["apellidos"]
        telefono = request.form["telefono"]
        password = request.form["password"]

        cursor = mysql.connection.cursor()

        # Validar si la cédula ya existe
        cursor.execute("""SELECT id FROM usuarios WHERE cedula = %s""",(cedula,))
        usuario = cursor.fetchone()

        if usuario:
            mensaje = "La cédula ya está registrada."
            tipo_mensaje = "danger"
        else:
            password_encriptado = generate_password_hash(password)

            sql = """INSERT INTO usuarios(cedula,nombres,apellidos,telefono,password,rol)
            VALUES
            (%s,%s,%s,%s,%s,'Cliente')"""

            cursor.execute(sql,(cedula,nombres,apellidos,telefono,password_encriptado))
            mysql.connection.commit()


            mensaje = "Usuario registrado correctamente."
            tipo_mensaje = "success"

        cursor.close()

    return render_template("acceso/registro.html", mensaje=mensaje, tipo_mensaje=tipo_mensaje)
