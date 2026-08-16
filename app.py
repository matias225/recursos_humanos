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

    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "mysql+pymysql://root:admin@localhost:3306/recursos_humanos_db"
    )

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

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )