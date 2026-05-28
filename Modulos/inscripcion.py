class inscripcion:
    
    def __init__(self, matricula, materia, idprofesor, grupo):
        self.matricula = matricula
        self.materia, = materia,
        self.idprofesor = idprofesor
        self.grupo = grupo
        
    def mostrar_datos(self):
        print("matricula:", self.matricula)
        print("materia:", self.materia,)
        print("idprofesor:", self.idprofesor)
        print("grupo:", self.grupo)