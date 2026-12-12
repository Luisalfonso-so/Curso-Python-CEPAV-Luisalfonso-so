ciclo = True

si = 'si'
no = 'no'

print('\nEl siguiente programa solicita dos números e indica cuál es el mayor.')

while ciclo:
    num1 = float(input('\nPor favor ingrese el primer número: '))
    num2 = float(input('\nPor favor ingrese el segundo número: '))

    if num1>num2:
        print('\nEl mayor de los números es:',num1)
    elif num2>num1:
        print('\nEl mayor de los números es:',num2)
    else:
        print('\nAmbos números son iguales.')
        
    pregunta = str(input('\n¿Desea realizar otra comparación? (si/no): '))
    
    if pregunta==si:
        ciclo = True
    else:
        ciclo = False
        input('\nPresione enter para finalizar.')