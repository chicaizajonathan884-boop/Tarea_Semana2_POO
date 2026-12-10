# Clase Jugador
class Jugador:

    # Atributos
    def __init__(self, nombre, equipo, posicion, goles):
        self.nombre = nombre
        self.equipo = equipo
        self.posicion = posicion
        self.goles = goles

    # Metodo para mostrar informacion
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Equipo:", self.equipo)
        print("Posicion:", self.posicion)
        print("Goles:", self.goles)

    # Metodo para agregar goles
    def marcar_gol(self):
        self.goles += 1
        print(self.nombre, "ha marcado un gol. Total:", self.goles)


# Creacion de objetos
jugador1 = Jugador("Cristiano Ronaldo", "Al Nassr", "Delantero", 5)
jugador2 = Jugador("Lionel Messi", "Inter Miami", "Delantero", 8)

# Programa principal
print("===== SISTEMA DE JUGADORES DE FUTBOL =====")

print("\n--- JUGADOR 1 ---")
jugador1.mostrar_informacion()
jugador1.marcar_gol()

print("\n--- JUGADOR 2 ---")
jugador2.mostrar_informacion()
jugador2.marcar_gol()
