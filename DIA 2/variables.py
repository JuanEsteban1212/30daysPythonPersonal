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