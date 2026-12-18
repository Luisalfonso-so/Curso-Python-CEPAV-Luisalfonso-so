import random as r

numero_aleatorio = r.randint(1,100)

ciclo = True

si = 'si'
no = 'no'

#print(numero_aleatorio)

print('\nEl siguiente programa genera un número aleatorio, usted debe adivinarlo.')

print('\n¡Comencemos!')

while ciclo:
    
    try:
        
        numero = int(input('\nIngrese un número del 1 al 100: '))

        while numero != numero_aleatorio:
            
            if numero<0 or numero>100:
                
                print('\nEl número ingresado esta fuera del rango, intente nuevamente. ')
                numero = int(input('\nIngrese otro número del 1 al 100: '))
            
            elif numero<numero_aleatorio:
                
                print('\nEl número ingresado es menor. Intente nuevamente.')
                numero = int(input('\nIngrese otro número del 1 al 100: '))
                
            elif numero>numero_aleatorio:
                
                print('\nEl número ingresado es mayor. Intente nuevamente.')
                numero = int(input('\nIngrese otro número del 1 al 100: '))
                
                    
        print(f'\n¡Lo ha logrado! {numero} es igual a {numero_aleatorio}')
        
        salida = str(input('\n¿Desea comenzar otro juego? (si/no): ')).strip().lower()
        
        while salida != si and salida != no:
            print('\nOpción inválida.')
            salida = str(input('\n¿Desea comenzar otro juego? (si/no): ')).strip().lower()
            
        if salida == si:
            ciclo = True
            
        elif salida == no:
            ciclo = False
            break
    
    except Exception as error:
        
        print(f'\nEl tipo de dato ingresado no es correcto. {error}')
        
input('\nPresione enter para salir.')