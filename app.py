from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/denuncia", methods=["GET", "POST"])
def denuncia():
    mensaje = None

    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        motivo = request.form["motivo"]

        print(nombre, correo, motivo)

        mensaje = "Tu denuncia ha sido enviada, será revisada y atendida cuanto antes"

    return render_template("denuncia.html", mensaje=mensaje)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
