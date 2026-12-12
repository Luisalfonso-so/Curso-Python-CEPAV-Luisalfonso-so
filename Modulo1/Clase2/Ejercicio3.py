print('\nEste programa convierte la temperatura en grados Celcius a grados Fahrenheit.')

si = 'si'
no = 'no'
ciclo = True

while ciclo:

    celcius = float(input('\nPor favor ingrese la temperatura: '))

    conversion = ((celcius*(9/5))+32)

    print('\nLa temperatura es:',conversion,'grados Fahrenheit.')
    
    preg = str(input('\n¿Desea realizar otra conversión? (si/no): '))
    
    if preg == si:
        ciclo=True
        
    else:
        ciclo=False
        input('\nPresione enter para finalizar.')