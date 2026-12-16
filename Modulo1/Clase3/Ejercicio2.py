import random as r 

opciones = ['piedra','papel','tijeras']

respuesta_pc = r.randint(0,len(opciones)-1) #generador de la selección de la computadora.

cont=0 #contador para elegir al ganador luego de tres intentos.

