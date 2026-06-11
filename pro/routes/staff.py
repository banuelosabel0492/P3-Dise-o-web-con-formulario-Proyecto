from flask import Blueprint, render_template, request, redirect, url_for
from database import db

staff_bp = Blueprint('staff', __name__)
col = db['staff']

@staff_bp.route("/")
def ver_staff():
    lista = list(col.find())
    return render_template('stafftabla.html', staff=lista) # Renderiza la tabla nueva

@staff_bp.route("/nueva")
def formulario():
    return render_template('staff.html')

@staff_bp.route("/guardar", methods=["POST"])
def guardar():
    ultimo = col.find_one(sort=[("id_staff", -1)])
    
    if ultimo and "id_staff" in ultimo and ultimo["id_staff"] is not None:
        nuevo_id = ultimo["id_staff"] + 1
    else:
        nuevo_id = 1

    col.insert_one({
        "id_staff": nuevo_id,
        "Nombre Completo": request.form.get("nombre_completo"),
        "Área o Departamento": request.form.get("area_departamento"),
        "Puesto": request.form.get("puesto"),
        "Teléfono": request.form.get("telefono"),
        "Dirección": request.form.get("direccion"),
        "CURP": request.form.get("curp"),
        "RFC": request.form.get("rfc"),
        "Fecha de Ingreso": request.form.get("fecha_ingresso"),
        "Horario Laboral": request.form.get("horario_laboral")
    })
    
    return redirect(url_for('staff.ver_staff'))
# --- ELIMINAR STAFF ---
@staff_bp.route("/eliminar/<int:id>")
def eliminar(id):
    col.delete_one({"id_staff": id})
    return redirect(url_for('staff.ver_staff'))

# --- ABRIR FORMULARIO RELLENO PARA EDITAR ---
@staff_bp.route("/editar/<int:id>")
def editar(id):
    miembro = col.find_one({"id_staff": id})
    return render_template('staff.html', s=miembro, edicion=True)

# --- PROCESAR LOS CAMBIOS DE EDICIÓN ---
@staff_bp.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):
    col.update_one({"id_staff": id}, {"$set": {
        "Nombre Completo": request.form.get("nombre_completo"),
        "Área o Departamento": request.form.get("area_departamento"),
        "Puesto": request.form.get("puesto"),
        "Teléfono": request.form.get("telefono"),
        "Dirección": request.form.get("direccion"),
        "CURP": request.form.get("curp"),
        "RFC": request.form.get("rfc"),
        "Fecha de Ingreso": request.form.get("fecha_ingreso"),
        "Horario Laboral": request.form.get("horario_laboral")
    }})
    return redirect(url_for('staff.ver_staff'))