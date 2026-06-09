#Desde Flask vamos a importar Blueprint, que sirve para imprimir nuestras rutas, render_template que las renderiza, request que
#pide datos y url for que une nuestras rutas.
from flask import Blueprint, render_template, request, redirect, url_for
#SIEMPRE tenemos que llamar a la conexión con MongoDB. 
from database import db


doctores_bp = Blueprint('doctores', __name__)
#Este es el nombre de la colección dentro de la base de datos. 
col = db['doctores']

#Aquí hacemos la primera ruta, todo lo que tenga arroba al principio es una ruta. 
@doctores_bp.route("/")
#Esta es una función que nos ayudará a imprimir nuestros registros, es por ello que nos regresa un renderizado de nuestros registros. 
def ver_doctores():
    lista = list(col.find())
    return render_template('doctores.html', doctores=lista)

#Ahora vamos a renderizar nuestro formulario mediante esta ruta, y esta función. 
#Los nombres de las rutas son importantes porque las necesitamos para llamarlas después. 
@doctores_bp.route("/nueva")
def formulario():
    return render_template('doctores.html')
    #Aquí se llama al formulario, que está dentro de otro archivo HTML. 


#Esta es nuestra ruta para guardar nuevos registros. 
#POST siempre significa agregado, o integrar a algo. 

@doctores_bp.route("/guardar", methods=["POST"])
#Esta es la función donde vamos a almacenar los datos.
#Yo tengo este revoltijo raro para que los IDS de los empleados, citas o pacientes sean automáticos dependiendo del número de registros previos.

def guardar():
    ultimo = col.find_one(sort=[("id_staff", -1)])
    nuevo_id = (ultimo["id_staff"] + 1) if ultimo else 1
    #Estos son los requerimientos de mis registros, que los vamos a insertar en la colección. 
    col.insert_one({
    "id_cita":  nuevo_id,
    "Nombre Completo": request.form.get("Nombre Completo"),
    "Area o Departamento":   request.form.get("Area o Departamento"),
    "Puesto":    request.form.get("Puesto"),
    "Telefono":   request.form.get("Telefono"),
    "Direccion":  request.form.get("Direccion"),
    "CURP":  request.form.get("CURP"),
    "RFC":  request.form.get("RFC"),
    "Fecha de Ingreso":  request.form.get("Fecha de Ingreso"),
    "Horario Laboral":  request.form.get("Horario Laboral"),
})
    return redirect(url_for('staff.ver_staff'))
    #Y finalmente nos redirije a la página principal donde estan almacenadas todas las citas. 