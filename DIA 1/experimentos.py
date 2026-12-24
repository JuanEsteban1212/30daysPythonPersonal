nombre = 'juan'
edad= 20
altura = 1.75
estudiante = True

print(nombre)
print(edad)
print(altura)
print(estudiante)

print(type(nombre))
print(type(edad))
print(type(altura))
print(type(estudiante))


nombre = input('cual es tu nombre?')
edad = input('cual es tu edad?')
residencia = input('donde vives?')

print('tu nombre es', nombre, 'y tienes', edad, 'años y vives en', residencia)  

temperatura_c = float(input('escribe la temperatura en celsius: '))

farenheit = ((temperatura_c * 9/5)+32)
print('la temperatura en celcius es de :', temperatura_c, 'y en farenheit es de:', farenheit)

segundos = int(input('ingresa los segundos: '))

horas = segundos // 3600

print ('los segundos ingresados en horas son: ',horas)

segundos_sobrantes = segundos % 3600


minutos = segundos_sobrantes // 60

print('los minutos  son: ', minutos)

segundos_en_minutos = segundos_sobrantes // 60
print('los minutos en segundos son: ',segundos_en_minutos)