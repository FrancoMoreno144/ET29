from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from . import db

# --- MODELO DE USUARIO ---
class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(120), unique=True, nullable=False)
    contraseña_hash = db.Column(db.String(128), nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    rol = db.Column(db.String(20), default='alumno')

    # Relación con calificaciones, asistencias y reportes
    calificaciones = db.relationship('Calificacion', backref='alumno', lazy=True)
    asistencias = db.relationship('Asistencia', backref='alumno', lazy=True)
    reportes = db.relationship('Reporte', backref='usuario', lazy=True)

    def set_password(self, contraseña):
        self.contraseña_hash = generate_password_hash(contraseña)

    def check_password(self, contraseña):
        return check_password_hash(self.contraseña_hash, contraseña)

    def __repr__(self):
        return f'<Usuario {self.nombre}>'


# --- MODELO DE MATERIA ---
class Materia(db.Model):
    __tablename__ = 'materias'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    docente = db.Column(db.String(100), nullable=False)
    turno = db.Column(db.String(50), nullable=False)

    # Relación con calificaciones y asistencias
    calificaciones = db.relationship('Calificacion', backref='materia', lazy=True)
    asistencias = db.relationship('Asistencia', backref='materia', lazy=True)

    def __repr__(self):
        return f'<Materia {self.nombre}>'


# --- MODELO DE CALIFICACIÓN ---
class Calificacion(db.Model):
    __tablename__ = 'calificaciones'
    id = db.Column(db.Integer, primary_key=True)
    alumno_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey('materias.id'), nullable=False)
    nota = db.Column(db.Float, nullable=False)
    fecha = db.Column(db.Date, default=datetime.utcnow)

    def __repr__(self):
        return f'<Calificacion alumno={self.alumno_id} materia={self.materia_id} nota={self.nota}>'


# --- MODELO DE ASISTENCIA ---
class Asistencia(db.Model):
    __tablename__ = 'asistencias'
    id = db.Column(db.Integer, primary_key=True)
    alumno_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey('materias.id'), nullable=False)
    presente = db.Column(db.Boolean, default=True)
    fecha = db.Column(db.Date, default=datetime.utcnow)

    def __repr__(self):
        return f'<Asistencia alumno={self.alumno_id} materia={self.materia_id} presente={self.presente}>'


# --- MODELO DE EVENTOS ---
class Evento(db.Model):
    __tablename__ = 'eventos'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    fecha = db.Column(db.Date, nullable=False)
    categoria = db.Column(db.String(50), default='General')

    def __repr__(self):
        return f'<Evento {self.titulo}>'


# --- MODELO DE REPORTE (del panel admin) ---
class Reporte(db.Model):
    __tablename__ = 'reportes'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=True)

    def __repr__(self):
        return f'<Reporte {self.titulo}>'
