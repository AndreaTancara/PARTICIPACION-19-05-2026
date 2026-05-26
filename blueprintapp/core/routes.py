from flask import render_template, redirect, Blueprint

core = Blueprint("core", __name__)

@core.route("/")
def home():
    return redirect("/miembros/")