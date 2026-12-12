ciclo = True

si = 'si'
no = 'no'

while ciclo:
    
    nota1 = float(input('\nIngrese la primera nota: '))
    nota2 = float(input('Ingrese la segunda nota: '))
    nota3 = float(input('Ingrese la tercera nota: '))

    promedio = (nota1+nota2+nota3)/3

    print('\nEl promedio de las notas es:',promedio)
    
    preg = str(input('\n¿Desea ingresar nuevos datos? (si/no): '))
    
    if preg==si:
        ciclo = True
    else:
        ciclo = False
        input('\nPresione enter para cerrar el programa.')