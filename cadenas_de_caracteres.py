# #Ejemplo de cadena de caracteres con multiples lineas
#
# cadena = '''
# esta es una cadena
# en varias
# lineas
# '''
#
# cadena2 = 'hello'
#
# print(cadena)
#
# #recuperar primer caracter de la cadena de texto
#
# first_caracter = cadena2[4]
#
# print(first_caracter, 'THIS IS THE FIRST CARACTER')
#
#
# #inmutabilidad en cadenas
#
# ejemplo_cadena = 'carlos'
#
# # ejemplo_cadena[0] = 'C'
#
# # print(ejemplo_cadena)  ==> aqui sale un error
#
# #Tocaria reescribir la cadena
#
# ejemplo_cadena = 'Carlos'
#
# print(ejemplo_cadena)
#
# ejemplo_cadena.upper()
#
# print(ejemplo_cadena.upper())
#
# #salto de linea en cadenas Ej:
#
# print('esta es \nuna cadena papa')
#
# #tabulacion en python
#
# print('\tPython is great')
#
# # como concatenar cadenas usando el metodo join
#
# prueba1 = 'este'
# prueba2 = 'ejemplo'
#
# concatenar = ''.join([prueba1,' ', prueba2])
#
# print(concatenar)
#
# prueba3 = 'Python is great'
# prueba4 = 'and I love it'
#
# cadena_back = f'{prueba3} {prueba4}'
# print(cadena_back)
#
# #NOTE: las cadenas contienen metodos como javascript es util revisarlos para ver como funcionan
# # y asi poder trabajar con ellas de una mejor manera
#
#
# #como obtener el largo de una cadena
#
# print(len(prueba3))
#
#
# #SUBCADENAS USANDO SLICING EN PYTHON
#
# _my_new_string = 'I am andres alvarez'
# sliced_name = _my_new_string[-2]
#
# print(sliced_name)
#
# #BUSQUEDA DE SUBCADENAS EN PYTHON
# print(_my_new_string.find('alvarez'))
#
# #REEMPLAZAR SUBCADENAS EN PYTHON
# cadena_a_reemplazar = 'esta es una subcadena a reemplazar'
#
# nueva_cadena = cadena_a_reemplazar.replace('una', 'otra')
# print(cadena_a_reemplazar)
# print(nueva_cadena)
#
#
# #SEPARAR EN SUBCADENAS EN PYTHON
#
# datos_andres = 'Andres, Alvarez, 28, Colombian, 3025311396'
#
# datos_separados = datos_andres.split(',')
# print(datos_separados, 'datos separados')
#
#
# #MULTIPLICAR CADENAS EN PYTHON
#
# cadena_a_multiplicar = 'cadenamultiplicacion'
#
# resultado_cadena_multiplicacion = cadena_a_multiplicar  * 3
# print(resultado_cadena_multiplicacion)


#RETO -> Crear una direccion de email completa a partir de los siguientes datos
# El resultado final es --> andres.alberto.alvarez@softgic.com.co
# reto_nombre = 'Andres Alberto Alvarez Cartagena'
# reto_empresa = 'Softgic de laboratorios sas'
# reto_dominio = 'com.co.mx'
#
# ##SOLUTION
#
# reto_nombre_lowercase = reto_nombre.lower()
#
# reto_nombre_split = reto_nombre_lowercase.split(' ')
#
#
# reto_solution = f'{reto_nombre_split[0]}.{reto_nombre_split[1]}.{reto_nombre_split[2]}@{reto_empresa.lower()}.{reto_dominio} <<<<<<<'

# print(reto_solution)

#RETO SOLUTION #2

# reto_nombre_w_spaces = reto_nombre.replace(' ', '.')
# reto_nombre_lowercase = reto_nombre_w_spaces.lower()
#
# reto_empresa_w_spaces = reto_empresa.replace(' ', '').lower()
# reto_email = f'{reto_nombre_lowercase}@{reto_empresa_w_spaces}.{reto_dominio}'



# print(reto_email , '<------')

# contador = 1
#
# while contador <= 10:
#     print('contador ', contador)
#     contador += 1


# main_input = input('Enter the rows for the triangle: ')
#
# for row in range(0,int(main_input)):
#     print('*' * int(row))
#
#
#
#
# for i in range(0, 10):
#     if(i % 2 == 0):
#         continue
#     else:
#         print('This is a odd number')
#
#
# for k in range(0, 10):
#     if(k % 2 == 0):
#         print('This is a even number')
#         break
#     else:
#         print('This is a odd number')
#
#
#
# lista = ['Andres', 'Carlos', 'Julio', 'Mario']
#
# for j in range(0,len(lista)):
#     print('Hello ', lista[j])


#QUE ES UNA TUPLA EN PYTHON ?:
#Las tuplas son similares a las listas ya que tambien son una coleccion de datos ordenados pero las tuplas son inmbutables,
# lo que significa que una vez creada una tupla no es posible modificar su tamaño ni podemos agregar mas elementos,
# ni modificarlos ni eliminarlos

#Las tuplas suelen utilizarse para crear colecciones de datos que no deben cambiar con el tiempo

# tupla_numeros = (1, 2, 3, 4, 5)
# print(tupla_numeros)
#
#
# #para que un elemento solo sea una tupla hay que colocar una coma al final del elemento
# ejemplo_tupla = 'hola',
#
# print(ejemplo_tupla)


#DESEMPAQUETADO DE TUPLAS // UNPACKING

# product = ('POO1', 'CAMISA', 20.00)
#
# id, description, price = product
# print(id, description, price)


#DEFINIR UNA LISTA QUE ALMACENA TUPLAS

# product_list = [
#     ('ds23', 'camisa', 20.0),
#     ('dwd23', 'pantalon', 32.2),
#     ('313e', 'Gorra', 33.3)
# ]
#
#
#
# print('product_list es ', product_list)

#SETS EN PYTHON  -- A MENUDO LLAMADOS CONJUNTOS {  }


# my_new_set = {1,2,3,4}
#
#
# my_new_set.add(5)
#
# #NOTA: Si tratamos de agregar un valor a un set que ya se encuentra en dicho set el valor sera ignorado
#
# print(my_new_set)
#
# print(type(my_new_set))
#
# #Eliminar un elemento de un set
#
# my_new_set.remove(5)
# print(my_new_set)
#
#
# #COMPROBAR SI EXISTE UN ELEMENTO EN EL SET
#
# print('Existe el numero 1 en el set?', 1 in my_new_set )



#OPERACIONES CON SETS EN PYTHON
# a = {1,2,3,4,5}
# b = {3,4,5,6,7,8}
#
#
# union = a | b
#
# print(union)
#
# interseccion = a & b
#
# print(interseccion)
#
#
# diferencia = a -b
#
# print(diferencia)


#NOTA: Un set no garatantiza el orden de los elementos que en el mismo reciden


#NOTA: Para definir un Set vacio se utiliza la notacion Set( )



#DICCIONARIOS EN PYTHON

#Los diccionarios son una coleccion de datos ordenados y se almacenan en forma de llave:valor

#sintaxis de un diccionario

diccionario_persona = {
    'name':'Andres',
    'surname':'Alvarez',
    'phone':'312987432'
}
#
# #Acceder a los elementos del diccionario
#
# print(f'Nombre: {diccionario_persona["name"]}')
# print(f'Surname: {diccionario_persona.get("surname")}')
#
#
# #Modificar un valor del diccionario
#
# diccionario_persona['name'] = 'Alberto'
#
# #Agregar un nuevo elemento
#
# diccionario_persona['profesion'] = 'Ingeniero'
#
#
# #eliminar un elemento
#
# del diccionario_persona['surname']
#
# print(diccionario_persona, 'mostrando diccionario')


#ITERAR LOS ELEMENTOS DE UN DICCIONARIO (LLAVE, VALOR)
# for llave, valor in diccionario_persona.items():
#     print(llave, valor, '...')

#OBTENER LOS VALORES
# for valor in diccionario_persona.values():
#     print(valor)


#OBTENER LAS LLAVES
# for llave in diccionario_persona.keys():
#     print(llave)


#COMPRENSION DE LISTAS EN PYTHON

# cuadrados = [i**2 for i in range(5)]
# #[0, 1, 4, 9, 16]


# from sum_functions import sumar
#
# print(sumar(1,2))


# ALCANCE DE LAS VARIABLES EN PYTHON

# contador_global = 0   # <----- variable global

# def incrementar_contador():
#     #definir variable local
#     contador_local = 0
#
#     #usar la variable global
#     global contador_global
#
#     #incrementar la variable global
#     contador_global += 5
#     contador_local += 1
#
#     print(contador_local, '---> contador local')
#     print(contador_global, '---> contador local')
#     return True
#
#
#
# print(incrementar_contador(), 'Executing...')










