import sqlite3
from flask import Flask, request, render_template_string

app = Flask(__name__)

# --- CONFIGURACIÓN DE BASE DE DATOS (IGUAL QUE ANTES) ---
def init_db():
    conn = sqlite3.connect('vulnerable.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users 
                 (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)''')
    try:
        # Vulnerabilidad Día 4: Contraseña en texto plano
        c.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'supersecreto', 'admin')")
        c.execute("INSERT INTO users (username, password, role) VALUES ('usuario', '123456', 'user')")
        conn.commit()
    except:
        pass 
    conn.close()

init_db()

# --- PLANTILLA BASE CON DISEÑO (BOOTSTRAP) ---
# Esto hace que todas las páginas tengan el mismo estilo profesional
def get_base_html(content):
    return f'''
    <!doctype html>
    <html lang="es">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Auditoría App - Vulnerable</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body {{ background-color: #f8f9fa; }}
            .card {{ box-shadow: 0 4px 8px rgba(0,0,0,0.1); border: none; }}
            .header {{ background-color: #2c3e50; color: white; padding: 20px 0; margin-bottom: 30px; }}
        </style>
      </head>
      <body>
        <div class="header text-center">
            <h1>🛡️ Sistema de Auditoría (Vulnerable)</h1>
            <p>Laboratorio de Pruebas ISO/IEC 27002</p>
        </div>
        <div class="container">
            {content}
            <div class="text-center mt-4">
                <a href="/" class="btn btn-outline-secondary btn-sm">🏠 Volver al Inicio</a>
            </div>
        </div>
      </body>
    </html>
    '''

# --- RUTA DE INICIO ---
@app.route('/')
def index():
    content = '''
    <div class="row justify-content-center">
        <div class="col-md-8">
            <div class="alert alert-warning text-center">
                <strong>⚠️ Advertencia:</strong> Esta aplicación contiene vulnerabilidades intencionales.
            </div>
            <div class="list-group">
                <a href="/login" class="list-group-item list-group-item-action">
                    <div class="d-flex w-100 justify-content-between">
                        <h5 class="mb-1">🔴 Día 1 & 2: Login (SQL Injection)</h5>
                    </div>
                    <p class="mb-1">Prueba los scripts de ataque de inyección SQL aquí.</p>
                </a>
                <a href="/admin" class="list-group-item list-group-item-action">
                    <div class="d-flex w-100 justify-content-between">
                        <h5 class="mb-1">🟠 Día 3: Panel Administrativo</h5>
                    </div>
                    <p class="mb-1">Fallo de control de acceso (Broken Access Control).</p>
                </a>
                <a href="/register" class="list-group-item list-group-item-action">
                    <div class="d-flex w-100 justify-content-between">
                        <h5 class="mb-1">🟡 Día 4: Registro de Usuarios</h5>
                    </div>
                    <p class="mb-1">Almacenamiento inseguro de contraseñas (Texto plano).</p>
                </a>
            </div>
        </div>
    </div>
    '''
    return get_base_html(content)

# --- DÍA 1 y 2: SQL INJECTION ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    result_html = ""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # VULNERABILIDAD MANTENIDA
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        print(f"DEBUG SQL: {query}") 

        conn = sqlite3.connect('vulnerable.db')
        cursor = conn.cursor()
        try:
            cursor.execute(query) 
            user = cursor.fetchone()
            conn.close()
            if user:
                result_html = f'''<div class="alert alert-success mt-3">
                                    <h4>✅ Acceso Concedido</h4>
                                    <p>Bienvenido: <strong>{user[1]}</strong></p>
                                    <p>Rol: <span class="badge bg-primary">{user[3]}</span></p>
                                  </div>'''
            else:
                result_html = '<div class="alert alert-danger mt-3">❌ Credenciales Inválidas</div>'
        except Exception as e:
            result_html = f'<div class="alert alert-danger mt-3">💥 Error SQL (Evidencia): {e}</div>'

    form_html = f'''
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card p-4">
                <h3 class="text-center mb-3">Iniciar Sesión</h3>
                <form method="post">
                    <div class="mb-3">
                        <label class="form-label">Usuario</label>
                        <input type="text" name="username" class="form-control" placeholder="admin">
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Contraseña</label>
                        <input type="text" name="password" class="form-control" placeholder="***">
                    </div>
                    <button type="submit" class="btn btn-primary w-100">Entrar</button>
                </form>
                {result_html}
            </div>
            <div class="mt-3 text-muted small text-center">
                Intenta inyectar: <code>admin' OR '1'='1</code>
            </div>
        </div>
    </div>
    '''
    return get_base_html(form_html)

# --- DÍA 3: SIN RESTRICCIONES ---
@app.route("/admin")
def admin_panel():
    # VULNERABILIDAD MANTENIDA: No hay chequeo de sesión
    content = '''
    <div class="card border-danger">
        <div class="card-header bg-danger text-white">
            CONFIDENCIAL
        </div>
        <div class="card-body text-center">
            <h2 class="card-title text-danger">Panel Administrativo</h2>
            <p class="card-text lead">Si estás viendo esto sin loguearte, has encontrado la vulnerabilidad.</p>
            <hr>
            <div class="row">
                <div class="col-4"><button class="btn btn-outline-dark w-100">Borrar Usuarios</button></div>
                <div class="col-4"><button class="btn btn-outline-dark w-100">Ver Finanzas</button></div>
                <div class="col-4"><button class="btn btn-outline-dark w-100">Descargar BD</button></div>
            </div>
        </div>
    </div>
    '''
    return get_base_html(content)

# --- DÍA 4: REGISTRO INSEGURO ---
@app.route('/register', methods=['GET', 'POST'])
def register():
    msg = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # VULNERABILIDAD MANTENIDA: Sin Hash
        conn = sqlite3.connect('vulnerable.db')
        c = conn.cursor()
        c.execute(f"INSERT INTO users (username, password, role) VALUES ('{username}', '{password}', 'user')")
        conn.commit()
        conn.close()
        
        msg = f'''<div class="alert alert-success mt-3">
                    Usuario <strong>{username}</strong> registrado.<br>
                    <small>Revisa la base de datos, la contraseña "{password}" es legible.</small>
                  </div>'''

    content = f'''
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card p-4">
                <h3 class="text-center mb-3">Nuevo Registro</h3>
                <form method="post">
                    <div class="mb-3">
                        <label class="form-label">Nuevo Usuario</label>
                        <input type="text" name="username" class="form-control">
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Nueva Contraseña</label>
                        <input type="password" name="password" class="form-control">
                    </div>
                    <button type="submit" class="btn btn-success w-100">Registrar</button>
                </form>
                {msg}
            </div>
        </div>
    </div>
    '''
    return get_base_html(content)

if __name__ == '__main__':
    app.run(debug=True, port=5000)