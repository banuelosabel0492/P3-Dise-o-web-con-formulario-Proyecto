from flask import Blueprint, render_template, request, redirect, url_for
from database import db

doctores_bp = Blueprint('doctores', __name__)
col = db['doctores']

@doctores_bp.route("/")
def ver_doctores():
    lista = list(col.find())
    return render_template('doctorestabla.html', doctores=lista)

@doctores_bp.route("/nueva")
def formulario():
    return render_template('doctores.html', edicion=False)

@doctores_bp.route("/guardar", methods=["POST"])
def guardar():
    # Buscamos por id_doctores para generar el consecutivo correcto
    ultimo = col.find_one(sort=[("id_doctores", -1)])
    nuevo_id = (ultimo["id_doctores"] + 1) if (ultimo and "id_doctores" in ultimo) else 1

    col.insert_one({
        "id_doctores": nuevo_id, # <-- UNIFICADO A id_doctores
        "Nombre Completo": request.form.get("nombre_completo"),
        "RFC": request.form.get("rfc"),
        "Cédula Profesional": request.form.get("cedula_profesional"),
        "Especialidad": request.form.get("especialidad"),
        "Institución de Egreso": request.form.get("institucion_egreso"),
        "Turno": request.form.get("turno"),
        "Horario Laboral": request.form.get("horario_laboral"),
        "Consultorio": request.form.get("consultorio"),
        "Teléfono de Contacto": request.form.get("telefono_contacto")
    })
    return redirect(url_for('doctores.ver_doctores'))

# --- ELIMINAR DOCTOR ---
@doctores_bp.route("/eliminar/<int:id>") # <-- Aseguramos que Flask lo reciba como entero
def eliminar(id):
    col.delete_one({"id_doctores": id})
    return redirect(url_for('doctores.ver_doctores'))

# --- ABRIR FORMULARIO RELLENO PARA EDITAR ---
@doctores_bp.route("/editar/<int:id>") # <-- Cambiado a <int:id> para evitar conversiones manuales
def editar(id):
    doctor = col.find_one({"id_doctores": id}) # <-- Ya no necesitas usar int(id) aquí
    return render_template('doctores.html', d=doctor, edicion=True)

# --- PROCESAR LOS CAMBIOS DE EDICIÓN ---
@doctores_bp.route("/actualizar/<int:id>", methods=["POST"]) # <-- Mantenemos el entero
def actualizar(id):
    col.update_one({"id_doctores": id}, {"$set": {
        "Nombre Completo": request.form.get("nombre_completo"),
        "RFC": request.form.get("rfc"),
        "Cédula Profesional": request.form.get("cedula_profesional"),
        "Especialidad": request.form.get("especialidad"),
        "Institución de Egreso": request.form.get("institucion_egreso"),
        "Turno": request.form.get("turno"),
        "Horario Laboral": request.form.get("horario_laboral"),
        "Consultorio": request.form.get("consultorio"),
        "Teléfono de Contacto": request.form.get("telefono_contacto")
    }})
    return redirect(url_for('doctores.ver_doctores'))