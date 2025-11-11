from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.secret_key = 'clave-secreta'  
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///et29.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Inicializar extensiones
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main_bp.login'

    # Registrar blueprint
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app
