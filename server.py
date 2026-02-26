from flask import Flask, render_template, request
from conexion_sql import save_car, read_car

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register")
def register():
    return render_template("registrar.html") 

@app.route("/consult")
def consult():    
    return render_template("consultar.html")

@app.route("/register_car", methods=["post"])
def register_car():
    modelo = request.form.get("modelo")
    serie = request.form.get("serie")
    marca = request.form.get("marca")
    color = request.form.get("color")
    valor = request.form.get("valor")
    save_car(modelo, serie, marca, color, valor)
    return f"<h1> Registro exitoso</h1>"


@app.route("/consult_car", methods=["post"])
def consult_car():
    serie = request.form.get("serie")
    data = read_car(serie) 
    return f"El carro es: {data}"
    


if __name__ == "__main__":
    app.run(port=5000, debug=True)


