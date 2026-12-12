ciclo = True
si = 'si'
no = 'no'

print('\nEste programa indica el precio final de un producto luego de aplicar un descuento.')

while ciclo:
    
    precio = float(input('\nPor favor ingrese el precio: '))
    descuento = int(input('\nPor favor ingrese el porcentaje de descuento: '))

    calculo = (precio*descuento)/100
    total = precio-calculo

    print('\nEl precio luego de aplicar el descuento es:',total)
    
    fin = str(input('\n¿Desea realizar otro cálculo? (si/no): '))
    if fin==si:
        ciclo = True
    else:
        ciclo = False
        input('\nPresione enter para finalizar.')