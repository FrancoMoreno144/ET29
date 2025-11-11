from app.models import Reporte, Usuario
from app import db, create_app

app = create_app()

with app.app_context():
    user = Usuario.query.first()
    if not user:
        print("⚠️ No hay usuarios en la base de datos. Creá uno con create_admin.py primero.")
    else:
        categorias = ["Mantenimiento", "Tecnología", "Infraestructura", "Académico"]
        for i, cat in enumerate(categorias):
            r = Reporte(
                titulo=f"Reporte {i+1}",
                categoria=cat,
                descripcion="Ejemplo de prueba",
                usuario_id=user.id
            )
            db.session.add(r)
        db.session.commit()
        print("Reportes de prueba cargados correctamente.")