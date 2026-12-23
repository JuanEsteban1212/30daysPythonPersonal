#DIA 2 VARIABLES

nombre = 'juan'
apellido = 'campo'
nacionalidad = 'colombiano'
cuidad = 'popayan'
edad= 20
estudiante = True
skills = ['python', 'java', 'javascript']
info_personal = {'nombre': 'juan', 'apellido':'campo', 'edad':20}
print('hola, mundo')
print('hola',',','mundo')
print(len('hola, mundo'))
print('mi nombre es :', nombre)
print('mi apellido es :', apellido)
print('mi nacionalidad es :', nacionalidad)
print('vivo en la cuidad de :', cuidad)
print('tengo una edad de :', edad)
print('soy estudiante :', estudiante)
print('mis skills son :', skills)
print('información personal :', info_personal)

nombre, apellido, nacionalidad, edad, estudiante = 'juan', 'campo', 'colombiano', 20, True
print(nombre,apellido, edad, nacionalidad, estudiante,)
print('mi nombre es :', nombre)
print('mi apellido es :', apellido)
print ('mi nacionalidad es :', nacionalidad)
print('mi edad es :', edad)
print('soy estudiante :', estudiante)

nombre = input('cual es tu nombre? : ')
edad = input('cual es tu eddad? : ')
print('hola', nombre, 'binevenido a 30 dias de python, tu edad es de : ', edad, 'años')

print(type('juan'))
print (type(nombre))
print(type(10))
print(type(9.8))
print(type(10 +5j))
print(type(True))
print(type([1, 2, 3]))
print(type({'nombre': 'juan', 'apellido':'campo', 'edad':20}))
print(type(((1, 2, 3))))
print(type({1, 2, 3}))
print(type(zip  ([1, 2, 3], [4, 5, 6])))

#int a float
num_int = 10
print('num_int', num_int)
num_float = float(num_int)
print('num_float', num_float)

#float a int
gravedad = 9.81
print('gravedad', int(gravedad))

#int a str
num_int = 10
print('num_int', num_int)
num_str = str(num_int)
print('num_str' , num_str)

#str a int o float
num_str = '9.81'
num_float = float(num_str)
num_int= int(num_float)
print('num_int', num_int)
print('num_float', num_float)
num_int = int(num_float)
print('num_int', int(num_int))

nombre_principal = 'juan'
print(nombre_principal)
de_str_a_list = list(nombre_principal)
print('de_str_a_list', de_str_a_list)