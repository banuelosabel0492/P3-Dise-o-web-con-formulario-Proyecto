#Desde Flask vamos a importar Blueprint, que sirve para imprimir nuestras rutas, render_template que las renderiza, request que
#pide datos y url for que une nuestras rutas.
from flask import Blueprint, render_template, request, redirect, url_for
#SIEMPRE tenemos que llamar a la conexión con MongoDB. 
from database import db


historiales_bp = Blueprint('historiales', __name__)
#Este es el nombre de la colección dentro de la base de datos. 
col = db['historiales']

#Aquí hacemos la primera ruta, todo lo que tenga arroba al principio es una ruta. 
@historiales_bp.route("/")
#Esta es una función que nos ayudará a imprimir nuestros registros, es por ello que nos regresa un renderizado de nuestros registros. 
def ver_historiales():
    lista = list(col.find())
    return render_template('historiales.html', historiales=lista)

#Ahora vamos a renderizar nuestro formulario mediante esta ruta, y esta función. 
#Los nombres de las rutas son importantes porque las necesitamos para llamarlas después. 
@historiales_bp.route("/nueva")
def formulario():
    return render_template('historiales.html')
    #Aquí se llama al formulario, que está dentro de otro archivo HTML. 


#Esta es nuestra ruta para guardar nuevos registros. 
#POST siempre significa agregado, o integrar a algo. 

@historiales_bp.route("/guardar", methods=["POST"])
#Esta es la función donde vamos a almacenar los datos.
#Yo tengo este revoltijo raro para que los IDS de los empleados, citas o pacientes sean automáticos dependiendo del número de registros previos.

def guardar():
    ultimo = col.find_one(sort=[("id_staff", -1)])
    nuevo_id = (ultimo["id_staff"] + 1) if ultimo else 1
    #Estos son los requerimientos de mis registros, que los vamos a insertar en la colección. 
    col.insert_one({
    "Paciente ID":  nuevo_id,
    "Fecha y Hora": request.form.get("Fecha y Hora"),
    "Médico Asignado":   request.form.get("Médico Asignado"),
    "Presión Arterial":    request.form.get("Presión Arterial"),
    "Frecuencia Cardíaca":   request.form.get("Frecuencia Cardíaca"),
    "Saturación de Oxígeno":  request.form.get("Saturación de Oxígeno"),
    "Peso (KG)":  request.form.get("Peso (KG)"),
    "Temperatura":  request.form.get("Temperatura"),
    "Motivo de Consulta":  request.form.get("Motivo de Consulta"),
    "Padecimiento Actual":  request.form.get("Padecimiento Actual"),
})
    return redirect(url_for('staff.ver_staff'))
    #Y finalmente nos redirije a la página principal donde estan almacenadas todas las citas. 