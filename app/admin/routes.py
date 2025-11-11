from flask import render_template, redirect, url_for, session
from . import admin_bp

@admin_bp.route('/admin')
def admin_dashboard():
    # Verificar si el usuario está logueado y es administrador
    if 'user_email' not in session or session['user_email'] != 'admin@et29.edu.ar':
        return redirect(url_for('login'))

    # Datos de ejemplo (más adelante los traeremos de Firebase o SQLite)
    stats = {
        'alumnos': 125,
        'materias': 12,
        'eventos': 3,
        'pendientes': 8
    }

    return render_template('admin_dashboard.html', stats=stats)
