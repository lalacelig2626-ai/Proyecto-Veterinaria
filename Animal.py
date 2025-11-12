from db import db

class Animal(db.Model):
    
    #Nombre de tabla
    
    __tablename__="animal"
    #Conjunto de atributos que van a ser los campos de la tabla 
    
    #Llave primaria 
    id=db.Column(db.Integer, primary_key=True)
    nombre=db.Column(db.String(50))
    especie=db.Column(db.String(80))
    dueño=db.Column(db.String(70))
    
    #Método constructor para mapear datos a los campos definidos
    
    def __init__(self, nombre, especie, dueño):
        self.nombre = nombre
        self.especie = especie
        self.dueño = dueño