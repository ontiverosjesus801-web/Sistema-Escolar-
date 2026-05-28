
from Modulos.alumno import alumno
from Modulos.profesor import profesor
from Modulos.usuarios import usuario
from Modulos.inscripcion import inscripcion
from Modulos.materias import materia


print("--- REGISTRO DEL SISTEMA ESCOLAR ---\n")

alumno1 = alumno("Sebastian Ontiveros", "A202601", 95, "Grupo A")
alumno1.mostrar_datos()
print("-" * 40)

profesor1 = profesor("Ing. Eduardo Ontiveros", "eduontiv19", "Sistemas", 10.0)
profesor1.mostrar_datos()
print("-" * 40)

usuario1 = usuario("admin_juan", "ClaveSegura123", "Administrador")
usuario1.mostrar_datos()
print("-" * 40)

inscripcion1 = inscripcion("A202601", "Programación POO", "PROFE_SIST01", "Grupo A")
inscripcion1.mostrar_datos()
print("-" * 40)

# Instancia de Materia
materia1 = materia("Estructura de Datos", "ED005")
materia1.mostrar_datos()
print("-" * 40)