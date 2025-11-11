from app import create_app, db
from app.models import Usuario

app = create_app()

with app.app_context():
    # Verificamos si ya existe un admin
    admin_existente = Usuario.query.filter_by(correo="admin@gmail.com").first()
    if admin_existente:
        print("Ya existe un usuario administrador.")
    else:
        nuevo_usuario = Usuario(
            nombre="Administrador",
            correo="admin@gmail.com",
            rol="admin"
        )
        nuevo_usuario.set_password("admin123")
        db.session.add(nuevo_usuario)
        db.session.commit()
        print("Usuario administrador creado con éxito.")
        print("   Correo: admin@gmail.com")
        print("   Contraseña: admin123")
