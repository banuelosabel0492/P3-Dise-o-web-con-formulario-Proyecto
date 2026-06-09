#Desde Flask vamos a importar Blueprint, que sirve para imprimir nuestras rutas, render_template que las renderiza, request que
#pide datos y url for que une nuestras rutas.
from flask import Blueprint, render_template, request, redirect, url_for
#SIEMPRE tenemos que llamar a la conexión con MongoDB. 
from database import db


pacientes_bp = Blueprint('pacientes', __name__)
#Este es el nombre de la colección dentro de la base de datos. 
col = db['pacientes']

#Aquí hacemos la primera ruta, todo lo que tenga arroba al principio es una ruta. 
@pacientes_bp.route("/")
#Esta es una función que nos ayudará a imprimir nuestros registros, es por ello que nos regresa un renderizado de nuestros registros. 
def ver_pacientes():
    lista = list(col.find())
    return render_template('pacientes.html', pacientes=lista)

#Ahora vamos a renderizar nuestro formulario mediante esta ruta, y esta función. 
#Los nombres de las rutas son importantes porque las necesitamos para llamarlas después. 
@pacientes_bp.route("/nueva")
def formulario():
    return render_template('formpacientes.html')
    #Aquí se llama al formulario, que está dentro de otro archivo HTML. 


#Esta es nuestra ruta para guardar nuevos registros. 
#POST siempre significa agregado, o integrar a algo. 

@pacientes_bp.route("/guardar", methods=["POST"])
#Esta es la función donde vamos a almacenar los datos.
#Yo tengo este revoltijo raro para que los IDS de los empleados, citas o pacientes sean automáticos dependiendo del número de registros previos.

def guardar():
    ultimo = col.find_one(sort=[("id_pacientes", -1)])
    nuevo_id = (ultimo["id_pacientes"] + 1) if ultimo else 1
    #Estos son los requerimientos de mis registros, que los vamos a insertar en la colección. 
    col.insert_one({
    "ID Expediente":  nuevo_id,
    "Nombre Completo": request.form.get("Nombre Completo"),
    "Fecha de Nacimiento":   request.form.get("Fecha de Nacimiento"),
    "Edad":    request.form.get("Edad"),
    "Género":   request.form.get("Género"),
    "Dirección":  request.form.get("Dirección"),
    "Teléfono":  request.form.get("Teléfono"),
    "Tipo de Sangre":  request.form.get("Tipo de Sangre"),
    "Aseguranza":  request.form.get("Aseguranza"),
    "Ocupación":  request.form.get("Ocupación"),
    "Contacto de Emergencia":  request.form.get("Contacto de Emergencia"),
})
    return redirect(url_for('pacientes.ver_pacientes'))
    #Y finalmente nos redirije a la página principal donde estan almacenadas todas las citas. 