ciclo = True
si = 'si'
no = 'no'

print('\nEste programa calcula el Indice de Masa Corporal.')

while ciclo:
    
    altura = float(input('\nPor favor ingrese su altura: '))
    peso = float(input('\nPor favor ingrese su peso: '))

    imc= peso/(altura**2)

    print('\nSu Indice de Masa Corporal es:',imc)
    
    fin=str(input('\n¿Desea ingresar otros datos? (si/no): '))
    
    if fin==si:
        ciclo = True
    else:
        ciclo = False
        input('\nPresione enter para salir.')