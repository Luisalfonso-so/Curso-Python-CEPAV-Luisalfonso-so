try:
    resultado = 10/0
    
    print('\nEl resultado es',resultado)
    
#except Exception as error:
    
    #print('\nIntentalo más tarde...')

except ZeroDivisionError as error:
    
    print(f'Ups... intentálo más tarde {error}')
    print(f'El error es {error}')
    
    
    