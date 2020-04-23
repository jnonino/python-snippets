#!/usr/bin/env python3

diccionario = {}

diccionario["Clave1"] = "Valor1"
diccionario["Clave2"] = "Valor2"
diccionario["Clave3"] = "Valor3"

print("ANTES")
print(diccionario)

diccionario["NuevaClave2"] = diccionario.pop("Clave2")

print("DESPUES")
print(diccionario)
