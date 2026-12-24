#DIA 3 OPERADORES

print(True)
print(False)

#ejemplos integers

print('suma', 1 + 2 )
print('resta', 3 - 4)
print('multiplicacion', 3 * 4)
print('division', 4 / 2)
print('division', 6 / 2)
print('division', 7 / 2)
print('division sin lo que sobra', 7//2)
print('division sin lo que sobra', 7//3)
print('modulo', 3 % 2)
print('exponencial', 3**2)

#ejemplos floats

print('numero float, Pi', 3.14 )
print('numero float, gravedad ', 9.8)

#ejemplos numeros complejos

print('Numero complejo', 1 + 5j)
print('numero complejo', (1 + 1j) *(1 - 1j))


print('== Addition, Subtraction, Multiplication, Division, Modulus ==')

numero_1 = 3
numero_2 = 2

suma = numero_1+numero_2
diff= numero_1 - numero_2
multiplicacion = numero_1*numero_2
division = numero_1/numero_2
sobrante = numero_1%numero_2
division_sin_residuo = numero_1//numero_2
exponecial = numero_1**numero_2

print('a + b = ', suma)
print('a - b = ', diff)
print('a * b = ', multiplicacion)
print('a / b = ', division)
print('a % b = ', sobrante)
print('a // b = ', division_sin_residuo)
print('a ** b =', exponecial)

#calcular el area de un circulo 

radio = 10
area_circulo = 3.14*radio**2
print('el area del circulo es: ', area_circulo) 

#area del triangulo

base = 20
altura = 10
area_triangulo = base*altura
print('el area del triangulo es :',area_triangulo)

#Peso de un objeto 

masa= 75
gravedad = 9.81
peso_objeto = masa*gravedad
print('el peso del objeto es :', peso_objeto, 'N')

#densidad de un liquido 'Kg/m^3'

masa = 75
volumen = 0.075
densidad = masa/volumen
print(densidad, 'Kg/m^3')

#operadores de comparasion

print(3 > 2)
print(3 >= 2)
print(3 < 2)
print(2 < 3)
print(2 <= 3)
print(3 == 2)
print(3 != 2)
print(len('mango') == len('aguacate'))
print(len('mango') != len('aguacate'))
print(len('mango') < len('aguacate'))
print(len('pasta') == len('carne'))
print(len('tomate') == len('potato'))
print(len('python')>len('dragon'))

print('VERDADERO == VERDADERO ', True == True)
print('VERDADERO == FALSO ', True == False)
print('FALSO == FALSO ', False==False)

# is, is not, in, not in

print('1 es 1', 1 is 1)
print('1 no es 2', 1 is not 2)
print('J esta en Juan', 'J' in 'Juan')
print('G esta en Juan', 'G' not in 'Juan')
print('Coding' in 'Coding for all')
print('a esta en an', 'a' in 'an')
print('4 is 2**2', 4 is 2**2)

#operadores logicos and or not 

print(3 > 2 and 4 > 3) # True - because both statements are true
print(3 > 2 and 4 < 3) # False - because the second statement is false
print(3 < 2 and 4 < 3) # False - because both statements are false
print('True and True: ', True and True)
print(3 > 2 or 4 > 3)  # True - because both statements are true
print(3 > 2 or 4 < 3)  # True - because one of the statements is true
print(3 < 2 or 4 < 3)  # False - because both statements are false
print('True or False:', True or False)
print(not 3 > 2)     # False - because 3 > 2 is true, then not True gives False
print(not True)      # False - Negation, the not operator turns true to false
print(not False)     # True
print(not not True)  # True
print(not not False) # False
