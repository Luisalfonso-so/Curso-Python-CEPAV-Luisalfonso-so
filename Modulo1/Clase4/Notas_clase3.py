lista = ['apple','banana','cherry','varios','hola']

for elemento in lista:
    
    print(elemento)

print('\n')

for indice, valor in enumerate(lista): #el enumerate permite extraer el índice.
    if indice == 2:
        continue
        print(valor) #no imprime el valor porque el continue salta al siguiente bloque de código.
        
    else:
        
        print(valor)