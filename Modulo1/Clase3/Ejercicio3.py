print('\nEste programa calcula el factorial de un número.')

ciclo = True
si = 'si'
no = 'no'

while ciclo:
    
    try:
        
        numero = int(input('\nPor favor ingrese un número: '))
        
        while numero<0:
            
            print('\nEl número no puede ser negativo.')
            numero = int(input('\nPor favor ingrese un número válido: '))
            
        fact = 1
        
        for i in range(1,numero+1):
            fact *= i
        
        print(f'\nEl factorial de {numero} es: {fact}.')
        
        salida = str(input('\n¿Desea ingresar otro número? (si/no): ')).lower()
        
        while salida!=si and salida!=no:
            
            print('\nRespuesta invalida.')
            salida = str(input('\n¿Desea ingresar otro número? (si/no): ')).lower()
        
        if salida == si:
            ciclo = True
            
        elif salida == no:
            ciclo = False
            break

    except Exception as error:
        
        print(f'\nTipo de dato incorrecto:{error}')
        
input('\nPresione enter para cerrar el programa.')