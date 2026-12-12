ciclo = True

si = 'si'
no = 'no'

while ciclo:
    año = int(input('\nPor favor ingrese el año: '))

    if año%4==0 and año%100!=0: 
        print('\nEl año es bisiesto.')
        
    elif año%4==0 and año%100==0 and año%400!=0:
        print('\nEl año no es bisiesto.')
        
    elif año%4==0 and año%100==0 and año%400==0:
        print('\nEl año es bisiesto.')
    
    else:
        print('\nEl año no es bisiesto.')
        
    salida = input('\n¿Desea ingresar otro año? (si/no): ')
    if salida==si:
        ciclo = True
    else:
        ciclo = False
        print('\nPrograma finalizado.')