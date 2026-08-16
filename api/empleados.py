from decimal import Decimal, InvalidOperation

from flask import Blueprint, request
from flask_restful import Api, Resource
from marshmallow import ValidationError

from extensions import db
from models import Empleado
from schemas import EmpleadoSchema


# =========================================================
# Blueprint
# =========================================================

empleados_bp = Blueprint(
    "empleados",
    __name__,
    url_prefix="/api/empleados"
)


# =========================================================
# Flask-RESTful
# =========================================================

api = Api(empleados_bp)


# =========================================================
# Schemas
# =========================================================

empleado_schema = EmpleadoSchema()
empleados_schema = EmpleadoSchema(many=True)


# =========================================================
# Resources
# =========================================================

class EmpleadosResource(Resource):

    # GET /api/empleados
    def get(self):

        empleados = Empleado.query.all()

        return empleados_schema.dump(empleados), 200

    # POST /api/empleados
    def post(self):

        data = request.get_json()

        if not data:
            return {
                "error": "El cuerpo de la petición está vacío"
            }, 400

        try:

            validated_data = empleado_schema.load(data)

            empleado = Empleado(
                nombre=validated_data["nombre"],
                departamento=validated_data["departamento"],
                sueldo=validated_data["sueldo"]
            )

            db.session.add(empleado)
            db.session.commit()

            return empleado_schema.dump(empleado), 201

        except ValidationError as error:

            db.session.rollback()

            return {
                "error": "Datos inválidos",
                "detalles": error.messages
            }, 400

        except Exception as error:

            db.session.rollback()

            return {
                "error": "Error al crear el empleado",
                "detalles": str(error)
            }, 500


class EmpleadoResource(Resource):

    # GET /api/empleados/<id_empleado>
    def get(self, id_empleado):

        empleado = db.session.get(
            Empleado,
            id_empleado
        )

        if empleado is None:
            return {
                "error": "Empleado no encontrado"
            }, 404

        return empleado_schema.dump(empleado), 200

    # PUT /api/empleados/<id_empleado>
    def put(self, id_empleado):

        empleado = db.session.get(
            Empleado,
            id_empleado
        )

        if empleado is None:
            return {
                "error": "Empleado no encontrado"
            }, 404

        data = request.get_json()

        if not data:
            return {
                "error": "El cuerpo de la petición está vacío"
            }, 400

        try:

            validated_data = empleado_schema.load(
                data,
                partial=True
            )

            if "nombre" in validated_data:
                empleado.nombre = validated_data["nombre"]

            if "departamento" in validated_data:
                empleado.departamento = validated_data["departamento"]

            if "sueldo" in validated_data:
                empleado.sueldo = validated_data["sueldo"]

            db.session.commit()

            return empleado_schema.dump(empleado), 200

        except ValidationError as error:

            db.session.rollback()

            return {
                "error": "Datos inválidos",
                "detalles": error.messages
            }, 400

        except Exception as error:

            db.session.rollback()

            return {
                "error": "Error al actualizar el empleado",
                "detalles": str(error)
            }, 500

    # DELETE /api/empleados/<id_empleado>
    def delete(self, id_empleado):

        empleado = db.session.get(
            Empleado,
            id_empleado
        )

        if empleado is None:
            return {
                "error": "Empleado no encontrado"
            }, 404

        try:

            db.session.delete(empleado)
            db.session.commit()

            return {
                "mensaje": "Empleado eliminado correctamente"
            }, 200

        except Exception as error:

            db.session.rollback()

            return {
                "error": "Error al eliminar el empleado",
                "detalles": str(error)
            }, 500


# =========================================================
# Registrar Resources en el Blueprint
# =========================================================

api.add_resource(
    EmpleadosResource,
    ""
)

api.add_resource(
    EmpleadoResource,
    "/<int:id_empleado>"
)