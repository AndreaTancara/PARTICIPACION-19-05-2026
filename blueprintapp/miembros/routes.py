# Librerías
from flask import request, render_template, redirect, url_for, Blueprint, flash

# Base de datos     
from blueprintapp.core import db

# Modelo
from blueprintapp.miembros.models import Miembro

# Blueprint
bp_miembro = Blueprint(
    'bp_miembro',
    __name__,
    template_folder='templates'
)

# =========================
# LISTAR
# =========================
@bp_miembro.route("/")
def index():

    miembros = Miembro.query.all()

    return render_template(
        'miembro/index.html',
        miembros=miembros
    )

# =========================
# CREAR
# =========================
@bp_miembro.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':

        return render_template(
            'miembro/create.html'
        )

    elif request.method == 'POST':

        nombre = request.form.get('nombre')
        email = request.form.get('email')

        miembro = Miembro(
            nombre=nombre,
            email=email
        )

        db.session.add(miembro)
        db.session.commit()

        return redirect(
            url_for('bp_miembro.index')
        )
# =========================
# EDITAR
# =========================
@bp_miembro.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):

    miembro = Miembro.query.get_or_404(id)

    if request.method == 'GET':

        return render_template(
            'miembro/edit.html',
            miembro=miembro
        )

    elif request.method == 'POST':

        miembro.nombre = request.form.get('nombre')
        miembro.email = request.form.get('email')

        db.session.commit()

        return redirect(
            url_for('bp_miembro.index')
        )

# =========================
# ELIMINAR
# =========================
@bp_miembro.route("/delete/<int:id>")
def delete(id):

    miembro = Miembro.query.get_or_404(id)

    db.session.delete(miembro)
    db.session.commit()

    flash("Miembro eliminado correctamente ✅")

    return redirect(url_for("bp_miembro.index"))