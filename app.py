from flask import Flask, request, redirect, url_for, render_template


app = Flask(__name__)

# ---- Datos en memoria ----
tareas = []
siguiente_id = 1

def agregar_tarea(texto):
    global siguiente_id
    tareas.append({
        "id": siguiente_id,
        "texto": texto,
        "hecho": False
    })
    siguiente_id += 1

def completar_tarea(tarea_id):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tarea["hecho"] = True
            break

# ---- Rutas ----
from flask import Flask, render_template, request, redirect, url_for

@app.route("/")
def index():
    return render_template("index.html", tareas=tareas)



    html += """
    <form action="/agregar" method="post">
        <input type="text" name="texto" placeholder="Nueva tarea" required>
        <button type="submit">Agregar</button>
    </form>
    <ul>
    """

    for tarea in tareas:
        if tarea["hecho"]:
            html += f"<li><s>{tarea['texto']}</s></li>"
        else:
            html += f"<li>{tarea['texto']} <a href='/completar/{tarea['id']}'>✔</a></li>"

    html += "</ul>"
    return html

@app.route("/agregar", methods=["POST"])
def agregar():
    texto = request.form["texto"]
    agregar_tarea(texto)
    return redirect(url_for("index"))

@app.route("/completar/<int:tarea_id>")
def completar(tarea_id):
    completar_tarea(tarea_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
