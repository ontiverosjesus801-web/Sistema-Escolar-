class usuario:
    
    def __init__(self, idusuario, contrasena, rol):
        self.idusuario = idusuario
        self.contrasena = contrasena
        self.rol = rol
        
    def mostrar_datos(self):
        print("idusuario:", self.idusuario)
        print("Contrasena:", self.contrasena)
        print("rol:", self.rol)