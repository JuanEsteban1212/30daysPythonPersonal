mi_edad = int(20)
print(mi_edad)
mi_altura = float(1.2)
print(mi_altura,'m')
complejo = 3 + 2j
print(complejo)

print('== CALCULADOR DE AREA DE TRIANGULOS ==')
base = float(input('Ingresa la base de tu triangulo: '))
altura= float(input('Ingresa la altura del triangulo: '))
area_triangulo = 0.5*base*altura
print('El area de tu triangulo es:',area_triangulo,"m") 

print('== CALCULADOR DE PERIMETRO DE UN TRIANGULO')
lado_a = float(input('Ingresa el valor del primer lado: '))
lado_b = float(input('Ingresa el valor del segundo lado: '))
lado_c = float(input('Ingresa el valor del tercer lado: '))
perimetro = lado_a + lado_b + lado_c
print('el perimetro de tu triangulo es de:',perimetro,'m')

print('== CALCULADOR DE AREA Y PERIMETRO DE UN RECTANGULO')
base= float(input('Ingresa la base de tu rectangulo: '))
altura= float(input('Ingresa la altura de tu rectangulo: '))
area_rectangulo = base*altura
perimetro_rectangulo = 2*(base + altura)
print('el area de tu rectangulo es de',area_rectangulo,'y su perimetro es de',perimetro_rectangulo)

print('==CALCULADOR DE AREA Y CIRCUNFERENCIA DE UN CIRCULO')
radio= float(input('Ingresa el radio de tu circulo: '))
pi=3.14
area_circulo = pi*radio**2
circunferencia= 2*pi*radio
print('El area de tu circulo es de',area_circulo,'y su circunferencia es de',circunferencia)
x=0 
interseccion_de_y = y=2*x-2
print('la intersecion de y es (0,',interseccion_de_y,')')

y=0 
interseccion_de_x = 2+y
interseccion_de_x_2 = interseccion_de_x/2
print('la interseccion de x es (',interseccion_de_x_2,',0)')

y2= 0
y1= interseccion_de_y
x2= interseccion_de_x_2
x1= 0
pendiente_1 = (y2-y1)/(x2-x1)
print('la pendiente es:',pendiente_1)

#Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)

x1=2
y1=2
x2=6
y2=10

print('==Distancia euclidiana=')

distancia_euclidiana = ((x2-x1)**2 + (y2-y1)**2)**0.5
print(distancia_euclidiana)

print('==Pendiente==')
pendiente_2 =  (y2-y1)/(x2-x1)
print(pendiente_2)

comparacion= (pendiente_1==pendiente_2)
print(comparacion)

x=-2
y=x**2+6*x+9
print(y)

a= 'python'
b= 'dragon'
print(len(a))
print(len(b))
print(len(a)== len(b))
print(len(a)> len(b))

print('on' in 'python' and 'on' in 'dragon')

print('jargon' in ' I hope this course is not full of jargon')

print('on' not in 'python' and 'on' not in 'dragon')

largo= len('python')
print(largo)

a_float = float(largo)
print(a_float)

a_string = str(a_float)
print(a_string)

#Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
#rta/ si usamos el % podemos saberlo ya que si hacemos que por ejemplo un numero x le sacamos el modulo con % y si su resultado es 0 es par

x=8%2
print(x==0)

y= 7//3
z=2.7

print(y== int(z))

print('10' == 10)

print(int(float('9.8'))== 10)

horas = float(input('Escribe las horas que trabajas semanalmente: '))
ganancias = float(input('Escribe las ganancias que tienes por hora: '))
sueldo = horas*ganancias
print('Tu sueldo es de: ',sueldo)

años = int(input('Escribe cuantos años has vivido: '))
segundos = años * 31536000 
print('has vivido un total de',segundos,'segundos')

num_1, num_2, num_3, num_4, num_5 = int(input('escribe un numero: ')), int(input('escribe un numero: ')), int(input('escribe un numero: ')), int(input('escribe un numero: ')),int(input('escribe un numero: '))
print(f"{num_1} {1} {num_1} {num_1**2} {num_1**3}\n" f"{num_2} {1} {num_2} {num_2**2} {num_2**3}\n" f"{num_3} {1} {num_3} {num_3**2} {num_3**3}\n" f"{num_4} {1} {num_4} {num_4**2} {num_4**3}\n" 
      f"{num_5} {1} {num_5} {num_5**2} {num_5**3}")