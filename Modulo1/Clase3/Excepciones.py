try:
    resultado = 10/0
    
    print('\nEl resultado es',resultado)
    
except Exception as error:
    
    print('\nIntentalo más tarde...')
    print(f'Ups... intentálo más tarde {error}')

except ZeroDivisionError as error:
    
    print(f'Ups... intentálo más tarde {error}')
    print(f'El error es {error}')
    
    
    