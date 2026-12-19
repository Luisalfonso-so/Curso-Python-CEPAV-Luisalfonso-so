ciclo = True

si = 'si'
no = 'no'

almacenar = []
vocales = ['a','e','i','o','u','á','é','í','ó','ú']

cont_vocales = 0

print('\nEste programa cuenta las vocales en una frase.')

input('\nPresione enter para comenzar.')

while ciclo:
    
    try :
        
        frase = str(input('\nPor favor ingrese una frase: ')).lower()
        
        for i in frase:
            almacenar.append(i)

        for j in vocales:
            for k in almacenar:
                if j == k:
                    cont_vocales += 1
                
        print(f'\nEn la frase: "{frase}"\nHay un total de: {cont_vocales} vocales.')
        
        preg = str(input('\n¿Desea ingresar otra frase (si/no): ')).strip().lower()
        
        while preg != si and preg != no: #para manejar si el usuario ingresa una opción inválida.
            
            print('\nOpción inválida.')
            preg = str(input('\n¿Desea ingresar otra frase (si/no): ')).strip().lower()
            
        if preg == si:
            ciclo = True
            almacenar.clear()
            cont_vocales = 0
            
        elif preg == no:
            ciclo = False
            break
        
    except Exception as error:
        
        print(f'\nError en el tipo de dato {error}.')

input('\nPresione enter para finalizar.')