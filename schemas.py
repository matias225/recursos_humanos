from decimal import Decimal
from marshmallow import Schema, fields, validate, validates, ValidationError

class EmpleadoSchema(Schema):

    idEmpleado = fields.Integer(dump_only=True)

    nombre = fields.String(
        required=True,
        validate=validate.Length(
            min=1,
            max=100,
            error="El nombre debe tener entre 1 y 100 caracteres"
        )
    )

    departamento = fields.String(
        required=True,
        validate=validate.Length(
            min=1,
            max=100,
            error="El departamento debe tener entre 1 y 100 caracteres"
        )
    )

    sueldo = fields.Decimal(
        required=True,
        as_string=True,
        places=2
    )

    @validates("nombre")
    def validar_nombre(self, value, **kwargs):
        if not value.strip():
            raise ValidationError(
                "El nombre no puede estar vacío"
            )

    @validates("departamento")
    def validar_departamento(self, value, **kwargs):
        if not value.strip():
            raise ValidationError(
                "El departamento no puede estar vacío"
            )

    @validates("sueldo")
    def validar_sueldo(self, value, **kwargs):
        if value <= Decimal("0"):
            raise ValidationError(
                "El sueldo debe ser mayor que 0"
            )
