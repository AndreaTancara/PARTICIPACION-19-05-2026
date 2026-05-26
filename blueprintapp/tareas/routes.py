# Librerías
from flask import request, render_template, redirect, url_for, Blueprint, flash

# Base de datos
from blueprintapp.core import db

# Modelo
from blueprintapp.tareas.models import Tarea

# Blueprint
bp_tarea = Blueprint(
    'bp_tarea',
    __name__,
    template_folder='templates'
)

# =========================
# LISTAR
# =========================
@bp_tarea.route("/")
def index():

    tareas = Tarea.query.all()

    return render_template(
        'tareas/index.html',
        tareas=tareas
    )

# =========================
# CREAR
# =========================
@bp_tarea.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':

        return render_template(
            'tareas/create.html'
        )

    elif request.method == 'POST':

        descripcion = request.form.get('descripcion')

        completado = (
            True if 'completado' in request.form.keys()
            else False
        )

        tarea = Tarea(
            descripcion=descripcion,
            completado=completado
        )

        db.session.add(tarea)
        db.session.commit()

        return redirect(
            url_for('bp_tarea.index')
        )
# =========================
# EDITAR
# =========================
@bp_tarea.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):

    tarea = Tarea.query.get_or_404(id)

    if request.method == 'GET':

        return render_template(
            'tareas/edit.html',
            tarea=tarea
        )

    elif request.method == 'POST':

        tarea.descripcion = request.form.get('descripcion')

        tarea.completado = (
            True if 'completado' in request.form.keys()
            else False
        )

        db.session.commit()

        flash("Tarea actualizada correctamente ✅")

        return redirect(
            url_for('bp_tarea.index')
        )

# =========================
# ELIMINAR
# =========================
@bp_tarea.route("/delete/<int:id>")
def delete(id):

    tarea = Tarea.query.get_or_404(id)

    db.session.delete(tarea)
    db.session.commit()

    flash("Tarea eliminada correctamente 🗑️")

    return redirect(
        url_for('bp_tarea.index')
    )