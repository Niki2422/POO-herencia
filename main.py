from clases.heroe import Heroe
from clases.villano import Villano


superman = Heroe("Superman", 100, "volar")
joker = Villano("Joker", 80 , "Robar Bancos")

#-------------------------------

superman.identicarse() #Heredado
superman.mostrar_salud() #Heredado

superman.mostrar_poder() #Metodo (comportamiento) propio de Heroe

joker.identicarse() #Heredado
joker.mostrar_salud() #Heredado

joker.mostrar_habilidad() #Metodo (comportamiento) propio de Villano