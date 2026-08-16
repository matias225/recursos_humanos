import os

from dotenv import load_dotenv
load_dotenv()

from flask import Flask, jsonify
from extensions import db, migrate, cors

# Importante:
# Este import permite que SQLAlchemy conozca el modelo
# cuando Flask-Migrate genere las migraciones.
from models import Empleado
from api.empleados import empleados_bp

def create_app():
    app = Flask(__name__)

    # =====================================================
    # Configuración de la base de datos
    # =====================================================
    # Configurando las variables de forma individual
    # db_user = os.getenv("DB_USER")
    # db_password = os.getenv("DB_PASSWORD")
    # db_host = os.getenv("DB_HOST")
    # db_port = os.getenv("DB_PORT")
    # db_name = os.getenv("DB_NAME")
    # app.config["SQLALCHEMY_DATABASE_URI"] = (
    #    f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}")

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # =====================================================
    # Inicializar extensiones
    # =====================================================
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)

    # =====================================================
    # Registrar Blueprints
    # =====================================================
    app.register_blueprint(empleados_bp)

    # =====================================================
    # Ruta de prueba
    # =====================================================
    @app.route("/")
    def index():
        return jsonify({
            "mensaje": "API de Recursos Humanos funcionando"
        })
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=8080)
