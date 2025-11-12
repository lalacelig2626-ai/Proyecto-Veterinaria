from flask import Flask, render_template, request, redirect, url_for
from db import db
from Animal import Animal

class Programa:
    
    def __init__(self):
        
        self.app = Flask(__name__)
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///animales.sqlite3'
        
        #Agregar la db a nuestra aplicación
        db.init_app(self.app)
        
        self.app.add_url_rule('/', view_func=self.buscarTodos)
        self.app.add_url_rule('/nuevo', view_func=self.agregar, methods=["GET", "POST"])
        
        #Iniciar el servidor 
        with self.app.app_context():
            db.create_all()
        self.app.run(debug=True)
        
    def buscarTodos(self):
        
        return render_template('mostrarTodos.html', animales=Animal.query.all())
        
    def agregar(self):
        
        #Verificar si debe enviar el formulario o procesar los datos 
        if request.method=="POST":
            
            #Crear un objeto de la clase Animal con los valores del formulario 
            nombre=request.form['nombre']
            especie=request.form['especie']
            dueño=request.form['dueño']
            
            miAnimal=Animal(nombre, especie, dueño)
            
            #Guardar el objeto en la db
            db.session.add(miAnimal)
            db.session.commit()
            
            return redirect(url_for('buscarTodos'))
            
            
        return render_template('nuevoAnimal.html')
    
miPrograma=Programa()