class materia:
    
    def __init__(self, nombre, clave,):
        self.nombre = nombre
        self.clave = clave
        
    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Clave:", self.clave)