from flask import Flask, render_template
import pandas as pd
import os
from flask import Flask, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('acerca.html')
@app.route('/contacto') # Esta es la URL que escribes en el navegador
def contacto():         # El nombre de esta función debe ser único
    return render_template('contacto.html')

@app.route('/precios')
def precios():
    # Asegúrate de que el archivo se llame precios.html y esté en /templates
    return render_template('precios.html')

@app.route('/sobre-nosotros')
def informacion():
    return render_template('informacion.html')

@app.route('/nuestros-productos')
def productos():
    return render_template('productos.html')

@app.route('/celulares')
def celulares():
    # Aquí indicas el nombre del nuevo archivo HTML que crearás para los celulares
    return render_template('celulares.html') 

@app.route('/consultar_stock', methods=['POST'])
def consultar_stock():
    # Aquí va tu lógica de búsqueda en el Excel...
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Esto permite que use el puerto que le asigne el servidor (Render, Railway, etc.)
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
    app.run(debug=True)