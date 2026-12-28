#DIA 4 STRINGS 

letra = 'P' 
print(letra)
print(len(letra))

saludo = 'Hola, mundo'
print(saludo)
print(len(saludo))

frase = 'espero que estes disfrutando 30 dias en python'
print(frase)

string_multilinea = '''soy estudiante y me gusta estudiar.
no he encontrado algo mejor que aprender
es por eso que estoy haciendo ese reto
'''
print(string_multilinea)

string_multilinea = """soy estudiante y me gusta estudiar.
no he encontrado algo mejor que aprender
es por eso que estoy haciendo ese reto
"""
print(string_multilinea)

nombre = 'Juan'
apellido = 'Campo'
espacio = ' '
nombre_completo = nombre + espacio + apellido
print(nombre_completo)
print(len(nombre))
print(len(apellido))
print(len(nombre_completo))
print(len(apellido) > len(nombre))

#secuencias

print('espero estes bien \nestas?')
print('Dia\ttemas\tejercicios')
print("dia 1\t5\t5")
print("dia 2\t6\t20")
print("dia 3\t5\t23")
print("dia 4\t1\t35")
print("symbolo blacklash (\\)")
print('en todos los lenguajes de programacion se empieza con \"hola, mundo\"')

#String fomalizados

nombre = 'Juan'
apellido = 'Campo'
lenguaje= 'python'
string_formalizado = 'Soy %s %s. Soy estudiante de %s' %(nombre, apellido, lenguaje)
print(string_formalizado)

radio = 10
pi = 3.14
area = pi*radio**2
string_formalizado = 'El area del circulo con un radio de %d es %.2f.' %(radio, area)
print(string_formalizado)

librerias_python = ['Django', 'flask', 'numpy', 'Matplotlib', 'pandas']
string_formalizado = 'las siguientes librerias pertenecen a python %s. ' %(librerias_python)
print(string_formalizado)

#nuevo estilo para formalizar los strings
nombre = 'Juan'
apellido = 'Campo'
lenguaje= 'python'
string_formalizado ='Yo soy {} {}. estudio {}' .format(nombre, apellido, lenguaje)
print(string_formalizado)

a=3
b=4

print('{} + {} = {}'.format(a, b, a+b))
print('{} - {} = {}'.format(a,b, a-b))
print('{} * {} = {}'.format(a, b, a*b))
print('{} / {} = {:.2f}' .format(a,b, a/b))
print('{} % {} = {}'.format(a,b,a%b))
print('{} // {} = {}'.format(a,b, a//b))
print('{} ** {} ={}'.format(a,b, a**b))

#strings y numeros 

radio = 10
pi = 3.14
area = pi*radio**2
string_formalizado = 'El area del circulo con un radio de {} es {:.2f}'.format(radio,area)
print(string_formalizado)

a=3
b=4

a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')

language = 'Python'
a,b,c,d,e,f = language # unpacking sequence characters into variables
print(a) # P
print(b) # y
print(c) # t
print(d) # h
print(e) # o
print(f) # n

lenguaje = 'phyton'
primera_letra = lenguaje[0]
print(primera_letra)
segunda_letra = lenguaje[1]
print(segunda_letra)
ultimo_index = len(lenguaje)-1
ultima_letra = lenguaje[ultimo_index]
print(ultima_letra)

#de izquierda a derecha 
lenguaje = 'python'
ultima_letra = lenguaje[-1]
print(ultima_letra)
penultima_letra = lenguaje[-2]
print(penultima_letra)


#particion de los strings

lenguaje = 'Python'
primeras_tres = lenguaje[0:3]
print(primeras_tres)
ultimas_tres = lenguaje[3:6]
print(ultimas_tres)
#otra forma 
ultimas_tres = lenguaje[-3:]
print(ultimas_tres)
ultimas_tres = lenguaje[-2:]
print(ultimas_tres)

#poner los strings alreves

saludo = 'hola, mundo'
print(saludo[::-1])

#saltarse caracteres 
lenguaje = 'Python'
pto = lenguaje[0:6:2]
print(pto)

#metodos string 
#capitalize hace que la primera letra de una palabra se vuelva mayuscula
reto = 'treinta dias de python'
print(reto.capitalize())

#count cuenta cuantas veces esta la letra dentro de la frase, se puede poner un inicio y un final para que cuente desde ahi
 
reto = 'thirty days of python'
print(reto.count("y"))
print(reto.count("y", 7, 14))
print(reto.count("th"))

#endswith busca si la frase termina en una palabra especifica
reto = 'treinta dias de python'
print(reto.endswith("ta"))
print(reto.endswith("on"))

#expandtabs reemplaza el tab con espacios, es default son 8 espacios
reto = 'thirty\tdays\tof\tpython'
print(reto.expandtabs())
print(reto.expandtabs(10))

#find retorna el numero de index de el caracter que queramos, la primera ocurrencia
reto = 'thirty days of python'
print(reto.find("y"))
print(reto.find("th"))

#rfind retorna el numero de index de el caracter que queramos, la ultima ocurrencia
reto = 'thirty days of python'
print(reto.rfind("y"))
print(reto.rfind("th"))

#format hace que el string tenga un output mas decente

nombre = 'Juan'
apellido = 'Campo'
edad = 20
rol = 'estudiante'
skill = 'Python'
frase = 'hola mi nombre es {} {}.Tengo una edad de {} años, soy {} y actualmente estoy aprendiendo {}'.format(nombre, apellido, edad, rol, skill)
print(frase)

radio = 10
pi = 3.14
area = pi*radio**2
area_circulo = 'El area del circulo con un radio de {} es {}'.format(radio, area)
print(area_circulo)

#index, nos muestra el index mas pequeño de un substring
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.index(sub_string))  # 7


#rindex, nos muestra el index mas grande de nuesto substring
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.rindex(sub_string))  # 7
print(challenge.rindex('on', 8)) # 19

#isalnum(): Checks alphanumeric character
challenge = 'ThirtyDaysPython'
print(challenge.isalnum()) # True
challenge = '30DaysPython'
print(challenge.isalnum()) # True
challenge = 'thirty days of python'
print(challenge.isalnum()) # False, space is not an alphanumeric character
challenge = 'thirty days of python 2019'
print(challenge.isalnum()) # False


#isalpha(): Checks if all string elements are alphabet characters (a-z and A-Z)
challenge = 'thirty days of python'
print(challenge.isalpha()) # False, space is once again excluded
challenge = 'ThirtyDaysPython'
print(challenge.isalpha()) # True
num = '123'
print(num.isalpha())      # False

#isdecimal muestra si en nuestro string hay decimales (0-9)

reto = "treinta dias de python"
print(reto.isdecimal())
reto = "123"
print(reto.isdecimal())
challenge = '\u00B2'
print(challenge.isdigit())   # True 
challenge = '12 3'
print(challenge.isdecimal())  # False, space not allowed

#isnumeric(): Checks if all characters in a string are numbers or number related (just like isdigit(), just accepts more symbols, like ½)
num = '10'
print(num.isnumeric()) # True
num = '\u00BD' # ½
print(num.isnumeric()) # True
num = '10.5'
print(num.isnumeric()) # False

#isidentifier(): Checks for a valid identifier - it checks if a string is a valid variable name
challenge = '30DaysOfPython'
print(challenge.isidentifier()) # False, because it starts with a number
challenge = 'thirty_days_of_python'
print(challenge.isidentifier()) # True

#islower(): Checks if all alphabet characters in the string are lowercase
challenge = 'thirty days of python'
print(challenge.islower()) # True
challenge = 'Thirty days of python'
print(challenge.islower()) # False

#isupper(): Checks if all alphabet characters in the string are uppercase
challenge = 'thirty days of python'
print(challenge.isupper()) #  False
challenge = 'THIRTY DAYS OF PYTHON'
print(challenge.isupper()) # True

#join(): Returns a concatenated string
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = ' '.join(web_tech)
print(result) # 'HTML CSS JavaScript React'
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = '# '.join(web_tech)
print(result) # 'HTML# CSS# JavaScript# React'

#strip(): Removes all given characters starting from the beginning and end of the string
challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'

#replace(): Replaces substring with a given string
challenge = 'thirty days of python'
print(challenge.replace('python', 'coding')) # 'thirty days of coding'

#split(): Splits the string, using given string or space as a separator
challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty, days, of, python'
print(challenge.split(', ')) # ['thirty', 'days', 'of', 'python']

#title(): Returns a title cased string
challenge = 'thirty days of python'
print(challenge.title()) # Thirty Days Of Python

#swapcase(): Converts all uppercase characters to lowercase and all lowercase characters to uppercase characters
challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON

#startswith(): Checks if String Starts with the Specified String
challenge = 'thirty days of python'
print(challenge.startswith('thirty')) # True

challenge = '30 days of python'
print(challenge.startswith('thirty')) # False

