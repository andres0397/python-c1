#CONVERSION DE TIPOS DE DATOS

#CONVERTIR DE CADENA A NUMERO

# numero_cadena = '10'
#
# numero_entero = int(numero_cadena)
#
# print(numero_entero)

#CONVERTIR DE CADENA A FLOTANTE

# numero_cadena = '3.14'
#
# numero_flotante = float(numero_cadena)
#
# print(numero_flotante)


#CONVERTIR DE NUMERO A CADENA

# numero_entero = 25
# numero_cadena = str(numero_entero)
# print(numero_cadena)


#CONVERTIR A TIPO BOOLEANO

# Tipo bool es Falso en los siguientes casos
# Si el valor es 0, cadena vacía, o None, entonces regresa False
# Regresa True, si el valor es distinto de 0, si es distinto de cadena vacía
# y tambien si es distinto de None, incluye colecciones vacias

# numero_entero = 0
#
# booleano = bool(numero_entero)
# print(booleano) #print false
#
# numero_entero2 = 5
#
# booleano = bool(numero_entero2)
# print(booleano) #print true

#ENTRADA DE DATOS POR CONSOLA

# nombre = input('Introduce tu nombre: ')
#
# print(f'El nombre proporcionado fue: {nombre}')


#GENERACION DE NUMEROS ALEATORIOS

from random import randint
#
# #EJEMPLO DE USO PARA TIRAR UN DADO YA QUE SE ENCUENTRA ENTRE UNO Y SEIS (1,6)
# print(randint(1,6))


#GENERADOR DE ID UNICO

import string

# id_unico = randint(0, 9999)
# print(id_unico)



##OPERADORES EN PYTHON

#OPERADORES DE ASIGNACION QUE MUESTRAN QUE SE PUEDE ASIGNAR VARIAS VARIABLES EN UNA SOLA LINEA
# variable1, variable2 = 14, 15
#
# suma = variable1 + variable2
#
# print(suma)

#ASIGNACION DE VARIAS VARIABLES EN UNA SOLA LINEA USANDO LA ENTRADA POR CONSOLA:
#UTIL PARA RECOPILAR INFORMACION QUE PODRIA SER UNA LISTA A FUTURO

# user_name, user_last_name = input("Add your name and lastname splited by comas: ").split(',')
#
# print(user_name, user_last_name, 'User information')

#OPERADORES DE ASIGNACION COMPUESTOS

# suma_numero_uno, suma_numero_dos = 10, 15
#
# suma_numero_uno += suma_numero_dos
#
# print(suma_numero_uno, "RESULTADO DE +=")

#OPERADORES DE COMPARACION

# compare_one, compare_two = 15, 15
#
# print('are they equal ? ', compare_one == compare_two )


#ORDEN DE OPERADORES EN PYTHON EJEMPLO:

# resultado = 5 + 3 * 2 ** 2
# resultado2 = (5 + 3) * 2 ** 2
#
# print(resultado)
# print(resultado2)
