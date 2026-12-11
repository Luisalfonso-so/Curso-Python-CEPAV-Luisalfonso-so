si= 'si'
no = 'no'

ciclo=True

print('\nEste programa determina el área de un triangulo dadas su base y altura.')

while ciclo:

    base = float(input('\nPor favor ingrese la base del triangulo: '))
    altura = float(input('\nPor favor ingrese la altura del triangulo: '))
    area = (base*altura)/2
    print('\nEl área del triangulo es:',area)
    
    preg=input('\n¿Desea ingresar otros datos?: ')
    if preg==si:
        ciclo=True
    else:
        ciclo=False
        input('\nPresione enter para finalizar.')