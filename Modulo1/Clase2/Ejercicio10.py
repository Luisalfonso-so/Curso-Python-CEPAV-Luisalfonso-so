ciclo = True
si = 'si'
no = 'no'

print('\nEste programa indica el total de segundos dada una cantidad de horas, minutos y segundos')

while ciclo:
    
    horas = int(input('\nPor favor ingrese la cantidad exacta de horas: '))
    minutos = int(input('Por favor ingrese la cantidad exacta de minutos: '))
    segundos = int(input('Por favor ingrese la cantidad exacta de segundos: '))

    horas_seg = horas*3600
    minutos_seg = minutos*60
    total_seg = horas_seg+minutos_seg+segundos

    print('\nEl total es:',total_seg,'segundos.')
    
    end = str(input('\n¿Desea ingresar otros datos? (si/no): '))
    if end==si:
        ciclo = True
    else:
        ciclo = False
        print('\nAdios.')
        input('\nPresione enter para finalizar.')