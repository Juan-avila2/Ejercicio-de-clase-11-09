#Autor: Juan Felipe Avila Rodriguez

#¿En qué area está enfocado tu proyecto?
#¿Cuál es tu idea para el proycto?
#¿Tienes tiempo para trabajar en equipo?


class Encuesta:
    def __init__(self):
        self.pregunta_1 = "¿En qué área está enfocado tu proyecto?"
        self.pregunta_2 = "¿Cuál es tu idea para el proyecto?"
        self.pregunta_3 = "¿Tienes tiempo para trabajar en equipo?"
        self.resultados = ""
        
    def respuestas(self, estudiante, r1, r2, r3):
        self.resultados += f"\nEstudiante : {estudiante.nombre} de {estudiante.carrera}\n"
        self.resultados += f"{self.pregunta_1}: {r1}\n "
        self.resultados += f"{self.pregunta_2}: {r2}\n "
        self.resultados += f"{self.pregunta_3}: {r3}\n "

    def mostrar_resultados(self):
        print("\n Resultados de la encuesta")
        print(self.resultados)

class Estudiante:
    def __init__(self ,nombre ,carrera):
        self.nombre = nombre
        self.carrera = carrera

encuesta = Encuesta()

n = int(input("¿Cuántas personas van a responder la encuesta?: "))
for _ in range(n):
    nombre = input("Nombre del estudiante: ")
    carrera = input("Carrera: ")
    estudiante = Estudiante(nombre, carrera)

    r1 = input(encuesta.pregunta_1 + " ")
    r2 = input(encuesta.pregunta_2 + " ")
    r3 = input(encuesta.pregunta_3 + " ")

    
    encuesta.respuestas(estudiante, r1, r2, r3)

encuesta.mostrar_resultados()