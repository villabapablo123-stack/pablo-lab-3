import webbrowser

# Contenido HTML con CSS incluido
html_content = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Plataforma Educativa Universidad Central</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <h1>Plataforma Educativa Universidad Central</h1>
        <nav>
            <ul>
                <li><a href="#">Inicio</a></li>
                <li><a href="#">Cursos</a></li>
                <li><a href="#">Contacto</a></li>
                <li><a href="#">Ayuda</a></li>
            </ul>
        </nav>
    </header>

    <main>
        <section class="formulario">
            <h2>Registro de Usuario</h2>
            <form>
                <label for="usuario">Nombre de Usuario:</label>
                <input type="text" id="usuario" name="usuario" placeholder="Ingrese su nombre de usuario" required>

                <label for="correo">Correo Electrónico:</label>
                <input type="email" id="correo" name="correo" placeholder="usuario@ejemplo.com" required>

                <label for="password">Contraseña:</label>
                <input type="password" id="password" name="password" placeholder="Ingrese su contraseña" required>

                <fieldset>
                    <legend>Género</legend>
                    <label><input type="radio" name="genero" value="masculino"> Masculino</label>
                    <label><input type="radio" name="genero" value="femenino"> Femenino</label>
                    <label><input type="radio" name="genero" value="otro"> Otro</label>
                    <label><input type="radio" name="genero" value="nulo"> Prefiero no decirlo</label>
                </fieldset>

                <fieldset>
                    <legend>Seleccione sus intereses:</legend>
                    <label><input type="checkbox" name="intereses" value="programacion"> Programación</label>
                    <label><input type="checkbox" name="intereses" value="diseno"> Diseño Gráfico</label>
                    <label><input type="checkbox" name="intereses" value="marketing"> Marketing Digital</label>
                    <label><input type="checkbox" name="intereses" value="ciencia_datos"> Ciencia de Datos</label>
                    <label><input type="checkbox" name="intereses" value="robotica"> Robótica</label>
                    <label><input type="checkbox" name="intereses" value="inteligencia_artificial"> Inteligencia Artificial</label>
                </fieldset>

                <button type="submit">Registrar</button>
            </form>
        </section>

        <section class="github">
            <h3>Conéctate con nosotros</h3>
            <p>
                📁 Repositorio del proyecto en <a href="https://github.com/tu_usuario/tu_repositorio" target="_blank">GitHub</a><br>
                🌐 Versión en línea: <a href="https://tu_usuario.github.io/tu_repositorio" target="_blank">GitHub Pages</a>
            </p>
        </section>
    </main>

    <footer>
        <p>&copy; 2025 Universidad Central | Todos los derechos reservados</p>
    </footer>
</body>
</html>
"""

# Guardar el HTML
with open("index.html", "w", encoding="utf-8") as file:
    file.write(html_content)

# Crear CSS
css_content = """
body {
    font-family: 'Segoe UI', Arial, sans-serif;
    margin: 0;
    padding: 0;
    background-color: #f4f6f8;
    color: #222;
}

header {
    background-color: #003366;
    color: white;
    padding: 20px;
    text-align: center;
}

nav ul {
    list-style: none;
    padding: 0;
    display: flex;
    justify-content: center;
    gap: 15px;
}

nav a {
    color: #aad4ff;
    text-decoration: none;
    font-weight: bold;
}

nav a:hover {
    color: #fff;
    text-decoration: underline;
}

main {
    padding: 30px;
}

.formulario {
    background-color: #fff;
    padding: 25px;
    border-radius: 10px;
    max-width: 700px;
    margin: 0 auto;
    box-shadow: 0 0 10px rgba(0,0,0,0.2);
}

form {
    display: flex;
    flex-direction: column;
    gap: 15px;
}

label {
    font-weight: bold;
}

input[type="text"],
input[type="email"],
input[type="password"] {
    width: 100%;
    padding: 10px;
    border: 1px solid #ccc;
    border-radius: 5px;
}

fieldset {
    border: 1px solid #ccc;
    border-radius: 5px;
    padding: 10px;
}

legend {
    font-weight: bold;
}

button {
    background-color: #007bff;
    color: white;
    padding: 10px;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-size: 16px;
}

button:hover {
    background-color: #0056b3;
}

.github {
    text-align: center;
    margin-top: 40px;
}

.github a {
    color: #007bff;
    text-decoration: none;
}

.github a:hover {
    text-decoration: underline;
}

footer {
    background-color: #003366;
    color: white;
    text-align: center;
    padding: 15px;
    margin-top: 40px;
}
"""

# Guardar CSS
with open("style.css", "w", encoding="utf-8") as file:
    file.write(css_content)

# Abrir en el navegador
webbrowser.open("index.html")
