from flask import Blueprint, render_template, request, redirect, url_for
from database import db

historiales_bp = Blueprint('historiales', __name__)
col = db['historiales']

@historiales_bp.route("/")
def ver_historiales():
    # Buscamos los registros y los mandamos al archivo de la TABLA
    lista = list(col.find())
    return render_template('historialestabla.html', historiales=lista)

@historiales_bp.route("/nueva")
def formulario():
    # Esta ruta sigue abriendo tu formulario original para capturar datos
    return render_template('historiales.html')

@historiales_bp.route("/guardar", methods=["POST"])
def guardar():
    ultimo = col.find_one(sort=[("id_historial", -1)])
    
    if ultimo and "id_historial" in ultimo and ultimo["id_historial"] is not None:
        nuevo_id = ultimo["id_historial"] + 1
    else:
        nuevo_id = 1

    col.insert_one({
        "id_historial": nuevo_id,
        "Fecha y Hora": request.form.get("fecha_hora"),
        "Médico Asignado": request.form.get("medico_asignado"),
        "Presión Arterial": request.form.get("presion_arterial"),
        "Frecuencia Cardíaca": request.form.get("frecuencia_cardiaca"),
        "Saturación de Oxígeno": request.form.get("saturacion_oxigeno"),
        "Peso (KG)": request.form.get("peso_kg"),
        "Temperatura (°C)": request.form.get("temperatura_c"),
        "Motivo de Consulta": request.form.get("motivo_consulta"),
        "Padecimiento Actual": request.form.get("padecimiento_actual"),
        "Diagnóstico": request.form.get("diagnostico"),
        "Medicamento": request.form.get("medicamento"),
        "Dosis": request.form.get("dosis"),
        "Frecuencia": request.form.get("frecuencia"),
        "Duración": request.form.get("duracion"),
        "Estudios Solicitados": request.form.get("estudios_solicitados"),
        "Resultados Adjuntos": request.form.get("resultados_adjuntos"),
        "Nota Extra": request.form.get("nota_extra"),
        "Alergias": request.form.get("alergias")
    })
    
    return redirect(url_for('historiales.ver_historiales'))
# --- ELIMINAR HISTORIAL ---
@historiales_bp.route("/eliminar/<int:id>")
def eliminar(id):
    col.delete_one({"id_historial": id})
    return redirect(url_for('historiales.ver_historiales'))

# --- ABRIR FORMULARIO RELLENO PARA EDITAR ---
@historiales_bp.route("/editar/<int:id>")
def editar(id):
    historial = col.find_one({"id_historial": id})
    return render_template('historiales.html', h=historial, edicion=True)

# --- PROCESAR LOS CAMBIOS DE EDICIÓN ---
@historiales_bp.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):
    col.update_one({"id_historial": id}, {"$set": {
        "Fecha y Hora": request.form.get("fecha_hora"),
        "Médico Asignado": request.form.get("medico_asignado"),
        "Presión Arterial": request.form.get("presion_arterial"),
        "Frecuencia Cardíaca": request.form.get("frecuencia_cardiaca"),
        "Saturación de Oxígeno": request.form.get("saturacion_oxigeno"),
        "Peso (KG)": request.form.get("peso_kg"),
        "Temperatura (°C)": request.form.get("temperatura_c"),
        "Motivo de Consulta": request.form.get("motivo_consulta"),
        "Padecimiento Actual": request.form.get("padecimiento_actual"),
        "Diagnóstico": request.form.get("diagnostico"),
        "Medicamento": request.form.get("medicamento"),
        "Dosis": request.form.get("dosis"),
        "Frecuencia": request.form.get("frecuencia"),
        "Duración": request.form.get("duracion"),
        "Estudios Solicitados": request.form.get("estudios_solicitados"),
        "Alergias": request.form.get("alergias")
    }})
    return redirect(url_for('historiales.ver_historiales'))