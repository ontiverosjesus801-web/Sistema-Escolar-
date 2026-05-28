class profesor:
    
    def __init__(self, nombre, usuario, departamento, calificacion):
        self.nombre = nombre
        self.usuario = usuario
        self.departamento = departamento
        self.calificacion = calificacion

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Usuario:", self.usuario)
        print("departamento:", self.departamento)
        print("calificacion:", self.calificacion)