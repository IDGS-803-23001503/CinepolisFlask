from flask import Flask, render_template
from flask_wtf.csrf import CSRFProtect
import forms

app = Flask(__name__)
app.secret_key = 'clave secreta'
csrf = CSRFProtect(app)

@app.route('/Cinepolis', methods=['GET', 'POST'])
def index():
    formulario_cinepolis = forms.CinepolisForm()
    costo_total = None

    if formulario_cinepolis.validate_on_submit():
        personas = formulario_cinepolis.cantidad_personas.data
        tickets = formulario_cinepolis.numero_boletos.data
        cineco_card = formulario_cinepolis.tiene_cineco.data

        if tickets > personas * 7:
            costo_total = 'No se pueden comprar más de 7 boletos por persona'
        else:
            precio_final = tickets * 12

            if tickets >= 6:
                precio_final *= 0.85
            elif tickets >= 3:
                precio_final *= 0.90

            if cineco_card == 'Si':
                precio_final *= 0.90

            costo_total = f"$ {precio_final:.2f}"

    return render_template('index.html', form=formulario_cinepolis, total=costo_total)

if __name__ == '__main__':
    app.run(debug=True, port=5002)
