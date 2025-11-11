from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from .forms import LoginForm, ForgotPasswordForm
from .models import Usuario, Reporte
from . import db, login_manager

# -------------------------------------------------------------
# 📘 Blueprint principal
# -------------------------------------------------------------
main_bp = Blueprint('main_bp', __name__)

# -------------------------------------------------------------
# 🔐 Cargar usuario en sesión
# -------------------------------------------------------------
@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))

# -------------------------------------------------------------
# 🌐 Ruta principal (redirección al login)
# -------------------------------------------------------------
@main_bp.route('/')
def index():
    return redirect(url_for('main_bp.login'))

# -------------------------------------------------------------
# 🔑 Login
# -------------------------------------------------------------
@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        correo = form.correo.data
        contraseña = form.contraseña.data

        # Validar correo institucional
        # Validar correo institucional
        if not (correo.endswith('@gmail.com') or correo.endswith('@alu.tecnica29de6.edu.ar')):
            flash('Debes usar tu correo institucional (@gmail.com o @alu.tecnica29de6.edu.ar)', 'danger')
            return redirect(url_for('main_bp.login'))


        # Buscar usuario
        user = Usuario.query.filter_by(correo=correo).first()

        # Validar credenciales
        if user and user.check_password(contraseña):
            login_user(user)
            flash('Inicio de sesión exitoso', 'success')

            # ✅ Redirección según rol
            if user.rol == 'admin':
                return redirect(url_for('main_bp.dashboard'))
            elif user.rol == 'alumno':
                return redirect(url_for('main_bp.alumno_dashboard'))
            else:
                flash('Tu rol no tiene un panel asignado.', 'warning')
                return redirect(url_for('main_bp.login'))

        else:
            flash('Correo o contraseña incorrectos', 'danger')

    return render_template('login.html', form=form)

# -------------------------------------------------------------
# 🔄 Recuperar contraseña
# -------------------------------------------------------------
@main_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    form = ForgotPasswordForm()

    if form.validate_on_submit():
        correo = form.correo.data
        user = Usuario.query.filter_by(correo=correo).first()

        if user:
            # Aquí podrías implementar la lógica real para recuperación
            # Ejemplo: enviar_correo_recuperacion(user)
            pass

        flash('Si el correo está registrado, recibirás un enlace para restablecer tu contraseña.', 'info')
        return redirect(url_for('main_bp.login'))

    return render_template('forgot_password.html', form=form)

# -------------------------------------------------------------
# 🚪 Cerrar sesión
# -------------------------------------------------------------
@main_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada correctamente', 'info')
    return redirect(url_for('main_bp.login'))

# -------------------------------------------------------------
# 🧭 Dashboard de Administrador
# -------------------------------------------------------------
@main_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.rol != 'admin':
        flash('Acceso denegado: esta sección es solo para administradores.', 'danger')
        return redirect(url_for('main_bp.alumno_dashboard'))

    total_usuarios = Usuario.query.count()
    total_reportes = Reporte.query.count()
    sesiones_activas = 1  # Ejemplo

    labels_usuarios = ["Enero", "Febrero", "Marzo", "Abril", "Mayo"]
    data_usuarios = [5, 8, 12, 7, 9]

    labels_reportes = ["Mantenimiento", "Tecnología", "Académico"]
    data_reportes = [3, 5, 2]

    return render_template(
        'dashboard.html',
        nombre=current_user.nombre,
        total_usuarios=total_usuarios,
        total_reportes=total_reportes,
        sesiones_activas=sesiones_activas,
        labels_usuarios=labels_usuarios,
        data_usuarios=data_usuarios,
        labels_reportes=labels_reportes,
        data_reportes=data_reportes
    )

# -------------------------------------------------------------
# ➕ Agregar usuario (solo admin)
# -------------------------------------------------------------
@main_bp.route('/agregar_usuario', methods=['POST'])
@login_required
def agregar_usuario():
    if current_user.rol != 'admin':
        return jsonify({'error': 'No tienes permisos para agregar usuarios.'}), 403

    nombre = request.form.get('nombre')
    correo = request.form.get('correo')
    contraseña = request.form.get('contraseña')

    if not (nombre and correo and contraseña):
        return jsonify({'error': 'Todos los campos son obligatorios.'}), 400

    # Validar correo institucional
    if not correo.endswith('@alu.tecnica29de6.edu.ar') and not correo.endswith('@et29.edu.ar'):
        return jsonify({'error': 'El correo debe ser institucional (@alu.tecnica29de6.edu.ar o @et29.edu.ar).'}), 400

    if Usuario.query.filter_by(correo=correo).first():
        return jsonify({'error': 'El correo ya está registrado.'}), 400

    # Si el correo empieza con "alu.", lo marcamos como alumno, si no, como admin
    rol = 'alumno' if 'alu.' in correo else 'admin'

    nuevo_usuario = Usuario(
        nombre=nombre,
        correo=correo,
        rol=rol
    )
    nuevo_usuario.set_password(contraseña)
    db.session.add(nuevo_usuario)
    db.session.commit()

    return jsonify({'mensaje': f'Usuario "{nombre}" agregado correctamente como {rol}.'})

# -------------------------------------------------------------
# 🎓 Dashboard de Alumno
# -------------------------------------------------------------
@main_bp.route('/alumno/dashboard')
@login_required
def alumno_dashboard():
    if current_user.rol != 'alumno':
        flash('Acceso denegado: esta sección es solo para alumnos.', 'danger')
        return redirect(url_for('main_bp.dashboard'))

    # Datos simulados (ejemplo)
    materias = [
        {'nombre': 'Gestión de los procesos productivos', 'profesor': 'Ing. López', 'color': '#4285F4'},
        {'nombre': 'Proyecto Informatico II', 'profesor': 'Prof. Martínez', 'color': '#DB4437'},
        {'nombre': 'Matemática', 'profesor': 'Lic. Pérez', 'color': '#F4B400'},
        {'nombre': 'Base de Datos', 'profesor': 'Ing. Gómez', 'color': '#0F9D58'},
    ]

    tareas = [
        {'titulo': 'TP1: Variables y tipos de datos', 'materia': 'Programación I', 'fecha_entrega': '2025-11-20'},
        {'titulo': 'Práctica 3: Ley de Ohm', 'materia': 'Electrónica', 'fecha_entrega': '2025-11-15'},
    ]

    return render_template(
        'alumno_dashboard.html',
        nombre=current_user.nombre,
        materias=materias,
        tareas=tareas
    )