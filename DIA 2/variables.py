first_name= "Thor"
last_name= "odinson"
full_name= first_name + " " + last_name
country = "asgard"
city = "valhalla"
age = 1500
year = 2026
is_married = False
is_true = True
is_light_on = True

first_name, country, age, is_married= 'Thor', 'asgard', 1500, False

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))


print(len(first_name))
print(len(last_name))

if len(first_name) > len(last_name):
    print('tu primer nombre es mas largo que tu apellido')
elif len(first_name) < len(last_name):
    print('tu apellido es mas largo que tu primer nombre')

num_one = 5
num_two = 4
diff = num_two - num_one
product = num_two * num_one
division = num_one / num_two
remainder= num_two % num_one
exp= num_one ** num_two
floor_division = num_one // num_two

radio_circulo = 30
pi = 3.1416
area_circulo = pi * radio_circulo**2
circunferencia_circulo = 2 * pi *radio_circulo

radio_circulo2 = input('escribe el radio del circulo: ')
area_circulo2 = pi * float(radio_circulo2)**2

first_name = input('escribe tu nombre: ' )
last_name =input('escribe tu apellido: ')
country= input('escribe tu nacionalidad: ')
age = int(input ('escribe tu edad: '))