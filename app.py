from flask import Flask, render_template
from datetime import datetime
app = Flask(__name__)
PRODUCTOS =[
    {"id":1, "nombre":"Camiseta", "precio":12.50, "categoria":"ropa", "emoji":"👕"},
    {"id":2, "nombre":"Gorra", "precio":10.50, "categoria":"ropa", "emoji":"🧢"},
    {"id":3, "nombre":"Taza", "precio":9.50, "categoria":"hogar", "emoji":"☕"},
    {"id":4, "nombre":"Mochila", "precio":22.50, "categoria":"accesorio", "emoji":"🎒"},
    {"id":4, "nombre":"Bufanda", "precio":38.50, "categoria":"accesorio", "emoji":"🧣"}
]
@app.route("/")
def inicio():
    return render_template("inicio.html", productos = PRODUCTOS)
@app.route("/hora")
def hora():
    return f"<h1>Son las {datetime.now():%H:%M:%S}</h1>"

if __name__ == "__main__":
    app.run(debug=True)