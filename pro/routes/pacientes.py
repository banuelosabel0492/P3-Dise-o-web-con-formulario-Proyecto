from flask import Blueprint, render_template, request, redirect, url_for
from database import db

pacientes_bp = Blueprint('pacientes', __name__)
col = db['pacientes']

@pacientes_bp.route("/")
def ver_pacientes():
    lista = list(col.find())
    return render_template('pacientestabla.html', pacientes=lista)

@pacientes_bp.route("/nueva")
def formulario():
    return render_template('pacientes.html')

@pacientes_bp.route("/guardar", methods=["POST"])
def guardar():
    # Buscamos el último registro para el ID autoincrementable
    ultimo = col.find_one(sort=[("id_pacientes", -1)])
    
    if ultimo and "id_pacientes" in ultimo and ultimo["id_pacientes"] is not None:
        nuevo_id = ultimo["id_pacientes"] + 1
    else:
        nuevo_id = 1

    # Insertamos controlando que las claves internas queden estéticas en Atlas
    col.insert_one({
        "id_pacientes": nuevo_id,
        "Nombre Completo": request.form.get("nombre_completo"),
        "Fecha de Nacimiento": request.form.get("fecha_nacimiento"),
        "Edad": request.form.get("edad"),
        "Género": request.form.get("genero"),
        "Dirección": request.form.get("direccion"),
        "Teléfono": request.form.get("telefono"),
        "Tipo de Sangre": request.form.get("tipo_sangre"),
        "Aseguranza": request.form.get("aseguranza"),
        "Ocupación": request.form.get("ocupacion"),
        "Contacto de Emergencia": request.form.get("c_emergencia")
    })
    
    return redirect(url_for('pacientes.ver_pacientes'))
# --- ELIMINAR PACIENTE ---
@pacientes_bp.route("/eliminar/<int:id>")
def eliminar(id):
    col.delete_one({"id_pacientes": id})
    return redirect(url_for('pacientes.ver_pacientes'))

# --- ABRIR FORMULARIO RELLENO PARA EDITAR ---
@pacientes_bp.route("/editar/<int:id>")
def editar(id):
    paciente = col.find_one({"id_pacientes": id})
    return render_template('pacientes.html', p=paciente, edicion=True)

# --- PROCESAR LOS CAMBIOS DE EDICIÓN ---
@pacientes_bp.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):
    col.update_one({"id_pacientes": id}, {"$set": {
        "Nombre Completo": request.form.get("nombre_completo"),
        "Fecha de Nacimiento": request.form.get("fecha_nacimiento"),
        "Edad": request.form.get("edad"),
        "Género": request.form.get("genero"),
        "Dirección": request.form.get("direccion"),
        "Teléfono": request.form.get("telefono"),
        "Tipo de Sangre": request.form.get("tipo_sangre"),
        "Aseguranza": request.form.get("aseguranza"),
        "Ocupación": request.form.get("ocupacion"),
        "Contacto de Emergencia": request.form.get("c_emergencia") # <-- Corregido para que coincida con el HTML
    }})
    return redirect(url_for('pacientes.ver_pacientes'))