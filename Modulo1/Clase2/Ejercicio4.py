ciclo = True
si = 'si'
no = 'no'
while ciclo:
    
    num = int(input('\nPor favor ingrese un número entero para determinar si es par o impar: '))
    if num%2==0:
        print('\nEl número ingresado es par.')
    else:
        print('\nEl número ingresado es impar.')
    
    preg = input('\nDesea ingresar otro número? (si/no): ')
    
    if preg==si:
        ciclo=True
    else:
        ciclo=False
        input('\nPresione enter para finalizar.')