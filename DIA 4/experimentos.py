#1
espacio = ' '

a = 'Thirty'
b = 'days'
c = 'of'
d = 'python'
#2

frase = a+espacio+b+espacio+c+espacio+d
print(frase)

palabra1 = 'coding'
palabra2 = 'for'
palabra3 = 'all'

frase = palabra1+espacio+palabra2+espacio+palabra3
print(frase)

#3
company = "Coding For All"
sub_string = "Coding"

#4
print(company)

#5
print(len(company))

#6 
print(company.upper())

#7
print(company.lower())

#8 
print(company.capitalize())
print(company.title())
print(company.swapcase())

#9
print(company[0:6])

#10
print(company.index(sub_string))
print(company.rindex(sub_string))
print(company.find("Coding"))
print(company.rfind(sub_string))
print(company.startswith(sub_string))
print(company.isalpha())

#11
nueva_frase= company.replace('Coding', 'Python')
print(nueva_frase)


#12
company = "Python for everyone"

print(company.replace("everyone", "All"))

print(company [:11] + "All")

#13

company = "Coding For All"

print(company.split())
company = "Coding, For, All"

print(company.split(', '))

#14

compañias = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(compañias.split(', '))

#15
index = company[0]
print(index)

#16
index = company[-1]
print(index)

#17
index = company [10]
print(index)

#18

frase = "Python For Everyone"
acronimo = frase[0] + frase[7] + frase [11]
print(acronimo)

#19

frase = "Coding For All"
acronimo = frase[0] + frase[7]+ frase[11]
print(acronimo)

#20
print(frase.index('C'))

#21
print(frase.index('F'))

#22
frase = "Coding For All People"
print(frase.rindex('l'))

#23
frase = 'You cannot end a sentence with because because because is a conjunction'
print(frase.find('because'))
print(frase.index('because'))

#24
print(frase.rindex('because'))
print(frase.rfind('because'))

#25 

print(frase[0:31] + frase[55:])

#26

print(frase.index('because'))

#27

print(frase[0:31] + frase[55:])

#28
frase = 'Coding For All'
print(frase.startswith('Coding'))

#29
print(frase.endswith('coding'))

#30

frase = '   Coding For All      ' 
print(frase.strip(" "))

#31

frase_1 = '30DaysOfPython'
print(frase_1.isidentifier())
frase_2 = 'thirty_days_of_python'
print(frase_2.isidentifier())

#la segunda por que es una manera valida de escribir una variable

#32

python_libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
espacio = ' '.join(python_libraries)
print(espacio)

#33 

frase = """I am enjoying this challenge.
I just wonder what is next."""

print(frase)

print("I am enjoying this challenge\n" "I just wonder what is next.")

#34

print("name\tage\tcountry\tcity")
print("Asabeneh250\tFinland\tHelsinki")

#35
radius = 10
area = 3.14 * radius ** 2
print('el area del circulo con un radio de {} es {} metros cuadrados'.format(radius,area))

#36

a= 8
b= 6

print("{} + {} = {}".format(a,b, a + b)) 
print("{} - {} = {}".format(a,b, a - b)) 
print("{} * {} = {}".format(a,b, a * b)) 
print("{} / {} = {:.2f}".format(a,b, a / b)) 
print("{} % {} = {}".format(a,b, a % b)) 
print("{} // {} = {}".format(a,b, a // b)) 
print("{} ** {} = {}".format(a,b, a ** b)) 

print(f'{a} + {b} = {a + b}')
print(f'{a} + {b} = {a-b}')
print(f'{a} * {b} = {a*b}')
print(f'{a} / {b} = {a/b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a //b}')
print(f'{a} ** {b} = {a**b}')