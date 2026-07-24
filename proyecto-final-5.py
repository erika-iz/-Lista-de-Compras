# Instrucciones: 
# 1. Lista Inicial: 
# a. Crea una lista llamada lista_compras que contenga al menos tres productos. 
# Ejemplo: ["Pan", "Leche", "Huevos"]. 


# 2. Funciones: 
# a. mostrar_lista(): Esta función debe mostrar todos los productos en la lista. 

# Pista: Puedes usar un bucle para recorrer los elementos de la lista. Piensa en cómo 
# mostrar cada producto de manera clara para el usuario. 

# b. agregar_producto(nombre): Esta función debe agregar un producto a la lista 
# si no está repetido. Si el producto ya existe, debe mostrar un mensaje indicando 
# que el producto ya está en la lista. 

# Pista: Antes de agregar el producto, verifica si ya existe en la lista. Puedes utilizar un 
# condicional para comprobar si el producto ya está presente en la lista, y si no, 
# agregarlo. Usa el método in para hacer esa verificación. 

# c. eliminar_producto(nombre): Esta función debe eliminar un producto de la 
# lista si existe. Si el producto no está en la lista, debe mostrar un mensaje indicando 
# que no se encuentra. 

# Pista: Al igual que con la adición, antes de eliminar un producto, debes verificar si 
# existe en la lista. Si el producto está presente, puedes usar el método remove() 
# para eliminarlo. Si no está en la lista, asegúrate de dar un mensaje claro indicando 
# que no se puede eliminar. 


# 3. Mostrar los Resultados: 
# a. Después de cada operación, muestra el estado actual de la lista de compras. 

# Pista: Cada vez que se agregue o elimine un producto, asegúrate de mostrar la lista 
# actualizada. Puedes hacerlo simplemente llamando a la función 
# mostrar_lista() después de cada operación. 

# b. Asegúrate de que se muestren mensajes claros indicando si un producto fue 
# agregado o eliminado correctamente.

# Escribe tu código aquí debajo :)

lista_compras = ["Pan", "Leche", "Huevos"]

def mostrar_lista ():
    print("hola, esta es tu lista de compras:",lista_compras)
mostrar_lista()

def agregar_producto(arreglo, nuevo_producto):
    if nuevo_producto in arreglo:
        print(f'El producto "{nuevo_producto}" a agregar ya existe')
    else:
        arreglo.append(nuevo_producto)
        print(f'producto "{nuevo_producto}" agregado exitosamente') 
    return arreglo 
agregar_producto(lista_compras, "carne")
agregar_producto(lista_compras, "carne")
mostrar_lista()

def eliminar_producto(arreglo, borrar_producto):
    if borrar_producto in arreglo:
        arreglo.remove(borrar_producto)
        print(f'producto "{borrar_producto}" se elimino exitosamente')
        
    else:
        print(f'El producto"{borrar_producto}" que desea eliminar no existe, intenta con otro')
    return arreglo 
eliminar_producto(lista_compras, "Pan")
eliminar_producto(lista_compras, "Pan")
mostrar_lista()