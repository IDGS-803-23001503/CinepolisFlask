from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, RadioField, SubmitField
from wtforms.validators import DataRequired, NumberRange

class CinepolisForm(FlaskForm):
    nombre_cliente = StringField('Nombre', validators=[DataRequired()])
    cantidad_personas = IntegerField('Cantidad compradores', validators=[DataRequired(), NumberRange(min=1)])
    numero_boletos = IntegerField('Cantidad de boletos', validators=[DataRequired(), NumberRange(min=1)])
    tiene_cineco = RadioField('Tarjeta Cinéco', choices=[('Si', 'Si'), ('No', 'No')], default='No')
    calcular_precio = SubmitField('Procesar')
