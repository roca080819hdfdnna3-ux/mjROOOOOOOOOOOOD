from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'clave_secreta'

USUARIO_VALIDO = "pepe"
PASSWORD_VALIDO = "123"

@app.route('/')
def index():
    if 'intentos' not in session:
        session['intentos'] = 0
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    usuario = request.form['usuario'].strip()
    password = request.form['password'].strip()

    if usuario.lower() == USUARIO_VALIDO.lower() and password == PASSWORD_VALIDO:
        session['usuario'] = usuario
        session['intentos'] = 0  # Reinicia intentos
        return redirect(url_for('dashboard'))
    else:
        # Sumar intento
        session['intentos'] = session.get('intentos', 0) + 1
        if session['intentos'] >= 3:
            return redirect(url_for('error'))
        else:
            restantes = 3 - session['intentos']
            mensaje = f"Usuario o contraseña incorrectos. Intentos restantes: {restantes}"
            return render_template('index.html', error=mensaje)

@app.route('/dashboard')
def dashboard():
    if 'usuario' in session:
        return render_template('dashboard.html', usuario=session['usuario'])
    return redirect(url_for('index'))

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('usuario', None)
    return redirect(url_for('index'))

@app.route('/error')
def error():
    return render_template('error.html')

if __name__ == '__main__':
    app.run(debug=True)
