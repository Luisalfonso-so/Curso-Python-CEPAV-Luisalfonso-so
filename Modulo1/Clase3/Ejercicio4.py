ciclo = True

si = 'si'
no = 'no'

input('\nPresione enter para comenzar.')

print('\nEste programa genera una pirámide de números.')

while ciclo:
    
    try:
        
        n=int(input('\nIngrese un número entero: '))
        
        while n<1:
            print('\nEl número debe ser positivo.')
            n=int(input('\nIngrese un número entero positivo: '))

        for i in range(1,n+1):
            
            for j in range(1,i+1):
                
                print(j,end=' ')
                
            print()
            
        preg = str(input('\n¿Desea generar otra pirámide? (si/no): ')).lower()
        
        while preg != si and preg != no:
            
            print('\nRespuesta incorrecta.')
            preg = str(input('\n¿Desea generar otra pirámide? (si/no): ')).lower()
        
        if preg == si:
            ciclo = True
        
        elif preg == no:
            ciclo = False
            break
                
    except Exception as error:
         print(f'\nError en el tipo de dato: {error}.')
         
input('\nPresione enter para cerrar.')