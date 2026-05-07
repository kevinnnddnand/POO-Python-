
class Alumno:
    

    def __init__(self, nombre, apellido, edad, curso):
        self.nombre = nombre.title()
        self.apellido = apellido.title()
        self.edad = edad
        self.curso = curso.upper()


    def programar(self):
        print(f"El alumno {self.nombre} está programando")



nombre = input("Ingrese el nombre del alumno: ")
apellido = input("Ingrese el apellido del alumno: ")
edad = int(input("Ingrese la edad: "))
curso = input("Ingrese el curso: ")


alumno1 = Alumno(nombre, apellido, edad, curso)


alumno1.programar()