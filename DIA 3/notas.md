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
pendiente = (y2-y1)/(x2-x1)
print('la pendiente es:',pendiente)