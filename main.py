from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1')
def ejercicio1_form():
    return render_template('ejercicio1.html')


@app.route('/ejercicio2')
def ejercicio2_form():
    return render_template('ejercicio2.html')


@app.route('/calcular_compra', methods=['POST'])
def calcular_compra():
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    cantidad = int(request.form['cantidad'])

    precio_tarro = 9000
    total_sin_descuento = cantidad * precio_tarro

    descuento_porcentaje = 0
    if 18 <= edad <= 30:
        descuento_porcentaje = 0.15
    elif edad > 30:
        descuento_porcentaje = 0.25

    monto_descuento = total_sin_descuento * descuento_porcentaje
    total_a_pagar = total_sin_descuento - monto_descuento

    return render_template(
        'ejercicio1.html',
        nombre=nombre,
        total_sin_descuento=total_sin_descuento,
        monto_descuento=monto_descuento,
        total_a_pagar=total_a_pagar,
        edad_ingresada=edad,
        cantidad_ingresada=cantidad
    )


@app.route('/verificar_login', methods=['POST'])
def verificar_login():
    usuario = request.form['usuario']
    contrasena = request.form['contrasena']

    mensaje = ""

    if usuario == "juan" and contrasena == "admin":
        mensaje = f"Bienvenido Administrador {usuario}"
    elif usuario == "pepe" and contrasena == "user":
        mensaje = f"Bienvenido Usuario {usuario}"
    else:
        mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)