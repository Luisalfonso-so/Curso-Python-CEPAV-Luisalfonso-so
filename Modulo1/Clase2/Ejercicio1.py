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
        op=input('\n')
        
        suma = n1+n2
        resta = n1-n2
        multiplicacion = n1*n2

        if op==s:
            print('\nEl resultado es:',suma)
            
            pregunta=str(input('\n¿Desea realizar otra operación?: '))
            if pregunta==si:
                ciclo=True
            else:
                ciclo=False
                break
        
        elif op==r:   
            print('\nEl resultado es:',resta)
            
            pregunta=str(input('\n¿Desea realizar otra operación?: '))
            if pregunta==si:
                ciclo=True
            else:
                ciclo=False
                break
                
        elif op==m:
            print('\nEl resultado es:',multiplicacion)
            
            pregunta=str(input('\n¿Desea realizar otra operación?: '))
            if pregunta==si:
                ciclo=True
            else:
                ciclo=False
                break
            
        elif op==d:
            if n2==0:
                
                print('\nNo se puede dividir entre cero.')
                n2 = float(input('Por favor ingrese un número distinto de cero: '))
                
                while n2==0:
                    
                    print('\nNo se puede dividir entre cero.')
                    n2 = float(input('Por favor ingrese un número distinto de cero: '))
                    
                division = n1/n2
                print('\nEl resultado es:',division)
                
                pregunta=str(input('\n¿Desea realizar otra operación?: '))
                if pregunta==si:
                    ciclo=True
                else:
                    ciclo=False
                    break
                    
            else:
                division = n1/n2
                print('\nEl resultado es:',division)
                
                pregunta=str(input('\n¿Desea realizar otra operación?: '))
                if pregunta==si:
                    ciclo=True
                else:
                    ciclo=False
                    input('\nPresione enter para finalizar.')
                    
    except Exception as error:
        
        print(f'\nError en el tipo de dato: {error}')
        
input('\nPresione enter para finalizar.')