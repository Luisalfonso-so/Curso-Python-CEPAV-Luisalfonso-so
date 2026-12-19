ciclo = True

s = '+'
r = '-'
m = '*'
d = '/'
si = 'si'
no = 'no'

print('\nEsta es una calculadora básica.')

while ciclo:
    
    try:
        
        n1 = float(input('\nPor favor ingrese un número: '))
        n2 = float(input('Por favor ingrese un número: '))
        print('\n¿Qué operación desea realizar? (+,-,*,/):')
        op = input('\n')
        
        while op != s and op != r and op != m and op != d: #para manejar un símbolo incorrecto.
            
            print('\nPor favor ingrese una operación válida.')
            op = input('\n')
        
        suma = n1+n2
        resta = n1-n2
        multiplicacion = n1*n2

        if op==s:
            print('\nEl resultado es:',suma)
        
        elif op==r:   
            print('\nEl resultado es:',resta)
                
        elif op==m:
            print('\nEl resultado es:',multiplicacion)
            
        elif op==d:
            if n2==0:
                
                print('\nNo se puede dividir entre cero.')
                n2 = float(input('Por favor ingrese un número distinto de cero: '))
                
                while n2==0:
                    
                    print('\nNo se puede dividir entre cero.')
                    n2 = float(input('Por favor ingrese un número distinto de cero: '))
                    
                division = n1/n2
                print('\nEl resultado es:',division)
                    
            else:
                division = n1/n2
                print('\nEl resultado es:',division)
                
        pregunta=str(input('\n¿Desea realizar otra operación? (si/no): ')).strip().lower()
        
        while pregunta != si and pregunta != no:
            
            print('\nOpción invalida.')
            pregunta=str(input('\n¿Desea realizar otra operación? (si/no): ')).strip().lower()
            
        if pregunta == si:
            ciclo=True
                
        elif pregunta == no:
            ciclo=False 
            break
                    
    except Exception as error:
        
        print(f'\nError en el tipo de dato: {error}')
        
input('\nPresione enter para finalizar.')