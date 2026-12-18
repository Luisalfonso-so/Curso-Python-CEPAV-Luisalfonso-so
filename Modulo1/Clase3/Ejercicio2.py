import random as r 

op = ['piedra','papel','tijeras']

si = 'si'
no = 'no'

print('\n¡Juguemos piedra, papel o tijera!')

input('\nPresione enter para comenzar.')

#contadores para elegir al ganador luego de tres intentos.
cont_pc = 0 
cont_user = 0

ciclo = True #ciclo infinito para que el juego se ejecute hasta obtener un ganador.

while ciclo:
    
    try:
        
        while cont_user<3 and cont_pc<3:
            
            opcion_usuario=str(input('\nPor favor ingrese su opción: ')).lower()
            
            opcion_pc = r.randint(0,len(op)-1) #generador de la selección de la computadora.
            indice_pc = op[opcion_pc] #para comparar con la opción aleatoria.
            
            if opcion_usuario == indice_pc:
                print(f'\n¡Empate! La PC también eligió {indice_pc}.')
                
            elif (opcion_usuario == 'piedra' and indice_pc == 'tijeras') or (opcion_usuario == 'papel' and indice_pc == 'piedra') or (opcion_usuario == 'tijeras' and indice_pc == 'papel'):
                print(f'\n¡Ganaste :D! La PC elegió {indice_pc}.')
                cont_user += 1
                
            elif opcion_usuario in op:
                print(f'\nPerdiste :(. La PC eligió {indice_pc}')
                cont_pc += 1
            
            else:
                print('\nOpción inválida. Intente de nuevo.')
                
        if cont_user == 3:
            print(f'\n¡Ganaste el juego, felicidades! :D ({cont_user} a {cont_pc}).')
            
        elif cont_pc == 3:
            print(f'\nPerdiste el juego, lo siento :( ({cont_pc} a {cont_user}).')
        
        cont_pc = 0
        cont_user = 0
        
        preg = str(input('\n¿Desea comenzar otro juego? (si/no): ')).strip().lower()
        
        while preg != si and preg != no:
            print('\nOpción inválida.')
            preg = str(input('\n¿Desea comenzar otro juego? (si/no): ')).strip().lower()
            
        if preg == si:
            ciclo = True
            
        elif preg == no:
            ciclo = False
            break
                
    except Exception as error:
        
        print(f'\nEl tipo de dato ingresado es incorrecto ({error})')    
        
input('\nPresione enter para finalizar.')