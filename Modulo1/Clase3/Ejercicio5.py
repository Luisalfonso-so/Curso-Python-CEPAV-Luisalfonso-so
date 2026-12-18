ciclo = True

si = 'si'
no = 'no'

elementos = []

#validador de contraseña

while ciclo:
    
    try:
        
        contraseña = str(input('Por favor ingrese su contraseña: '))
        
        for i in contraseña:
            elementos.append(i)
        
        print(elementos)
        break
   
        
    except Exception as error: 
        
        print(f'\nError en el tipo de dato {error}.')