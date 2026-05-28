class alumno:

    def __init__(self, nombre, matricula, calificacion, grupo):
        self.nombre = nombre
        self.matricula = matricula
        self.calificacion = calificacion 
        self.grupo = grupo               

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Matrícula:", self.matricula)
        print("Calificación:", self.calificacion)
        print("Grupo:", self.grupo)