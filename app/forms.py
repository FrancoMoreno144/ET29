from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email

class ForgotPasswordForm(FlaskForm):
    correo = StringField('Correo institucional', validators=[DataRequired(), Email()])
    submit = SubmitField('Enviar enlace de recuperación')

class LoginForm(FlaskForm):
    correo = StringField('Correo institucional', validators=[DataRequired(), Email()])
    contraseña = PasswordField('Contraseña', validators=[DataRequired()])
    submit = SubmitField('Iniciar sesión')


class ForgotPasswordForm(FlaskForm):
    correo = StringField('Correo institucional', validators=[DataRequired(), Email()])
    submit = SubmitField('Enviar enlace de recuperación')