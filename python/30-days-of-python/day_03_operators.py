#1.- Declara una variable entera que represente tu edad

age = 20

#2.- Declara una variable float que represente tu altura

height = 1.70

#3.- Declara una variable compleja

compleja = (1 + 1j)

#4.- Escribe un script que pida al usuario la base y la altura de un triángulo y calcule su área (Área = 0,5 x b x h).

base = float((input('Escriba la base: ')))
height_triangulo = float((input('escriba la altura: ')))

area_triangulo = 0.5 * base * height_triangulo

print('El area del triangulo es: ', area_triangulo)

#5.- Escribe un script que pida al usuario los lados a, b y c de un triángulo y calcule su perímetro (Perímetro = a + b + c).

lado_a = int(input('escribe lado a: '))
lado_b = int(input('escribe lado b: '))
lado_c = int(input('escribe lado c: '))

perimetro = lado_a + lado_b + lado_c

print('el perimetro del triangulo es:', perimetro)

#6.- Pide al usuario la longitud y la anchura de un rectángulo. Calcula su área (Área = largo x ancho) y su perímetro (Perímetro = 2 x (largo + ancho)).

longitud = int(input('Escribe la longitud: '))
anchura = int(input('Escribe la anchura: '))

area_rectangulo = longitud * anchura

print('El area del rectangulo es: ', area_rectangulo )

perimetro_rectanngulo = 2 * (longitud + anchura)

print('El perimetro del rectangulo es: ', perimetro_rectanngulo)

#7.- Pide al usuario el radio de un círculo. Calcula su área (Área = pi x r x r) y su circunferencia (Circunferencia = 2 x pi x r), con pi = 3.14.

pi = 3.14
radio_circle = float(input('Escriba el radio del circulo: '))

area_circle = pi * radio_circle ** 2
circunferencia_circle = 2 * pi * radio_circle

print('Área del círculo:', area_circle)
print('Circunferencia del círculo:', circunferencia_circle)

#8.- Calcula la pendiente, la intersección en x y la intersección en y de y = 2x - 2.

m = 2
b = -2

slope = m
y_intercept = m * 0 + b
x_intercept = -b / m

print("Pendiente (m):", slope)
print("Intersección en y:", y_intercept)
print("Intersección en x:", x_intercept)

#9.-La pendiente se calcula como (m = (y2 - y1) / (x2 - x1)). Encuentra la pendiente y la distancia euclídea entre los puntos (2, 2) y (6, 10).

x_1, y_1 = 2, 2
x_2, y_2 = 6, 10

dx = x_2 - x_1
dy = y_2 - y_1

slope_2 = dy / dx

print('la pendiente es:', slope_2)

euclidea = (dx ** 2 + dy ** 2) ** 0.5
print('La distancia euclidea es:', euclidea)

#10.-Compara las pendientes obtenidas en los ejercicios 8 y 9.

comparacion_pendientes = slope == slope_2
print('Son iguales las pendientes?:', comparacion_pendientes)

#11.-Calcula el valor de y para y = x^2 + 6x + 9. Prueba con distintos valores de x y encuentra cuándo y es 0.
x_3 = int(input('Ingresa un valor para x: '))
y = x_3 ** 2 + 6 * x_3 + 9
is_zero = y == 0

print('Para x =', x_3, '-> y =', y)
print('¿y es igual a 0?:', is_zero)


#12.-Encuentra la longitud de 'python' y 'dragon', y realiza una comparación ficticia.

python_len = len('python')
dragon_len = len('dragon')

falsy_comparison = python_len != dragon_len
print('Longitud de python:', python_len)
print('Longitud de dragon:', dragon_len)
print('Comparación falsa (6 != 6):', falsy_comparison)

#13.-Usa el operador and para comprobar si tanto 'python' como 'dragon' contienen 'on'.
word_1 = 'python'
word_2 = 'dragon'

both_have_on = ('on' in word_1) and ('on' in word_2)
print(both_have_on)


#14.-En la oración I hope this course is not full of jargon, usa el operador in para comprobar si contiene la palabra jargon.

sentence = 'I hope this course is not full of jargon'
neither_has_jargon = 'jargon' in sentence
print(neither_has_jargon)

#15.-Comprueba que ni 'dragon' ni 'python' contienen 'on'.

none_have_on = ('on' not in word_1) and ('on' not in word_2)
print(none_have_on)


#16.-Encuentra la longitud de 'python', conviértela a float y luego a string.

len_float = float(python_len)
len_str = str(len_float)
print(len_str, type(len_str))


#17.-Los números pares son divisibles por 2 con resto 0. ¿Cómo comprobar en Python si un número es par o impar?
number = 14
is_even = (number % 2) == 0

number_2 = 9
is_even_2 = (number_2 % 2) == 0

print('¿14 es par?:', is_even)
print('¿9 es par?:', is_even_2)

#18.-Comprueba si la división entera de 7 entre 3 es igual al valor entero de 2.7.
floor_div = 7 // 3
int_valor = int(2.7)
are_equal = floor_div == int_valor
print('¿7 // 3 == int(2.7)?:', are_equal)

#19.-Comprueba si el tipo de '10' es igual al tipo de 10.

same_type = type('10') == type(10)

print("¿type('10') == type(10)?:", same_type)

#20.-Comprueba si int('9.8') es igual a 10.

converted = int(float('9.8'))
result = converted == 10
print("¿int(float('9.8')) == 10?:", result)

#21.-Escribe un script que solicite las horas trabajadas y la tarifa por hora al usuario y calcule el salario.

units = float(input('Escribe tus horas trabajadas: '))
unit_price = float(input('Escribe tu tarifa por hora: '))

salario = units * unit_price

print('Tu salario es:', salario)

#22.- Escribe un script que pida al usuario los años vividos y calcule cuántos segundos ha vivido una persona (supongamos que puede vivir 100 años).

years_lived = int(input('¿Cuántos años has vivido?: '))
seconds_per_year = 365 * 24 * 60 * 60
total_seconds = years_lived * seconds_per_year
print('Has vivido', total_seconds, 'segundos')

#23.- Escribe un script en Python que muestre la siguiente tabla

n = 1
print(n, n ** 0, n ** 1, n ** 2, n ** 3)
n = 2
print(n, n ** 0, n ** 1, n ** 2, n ** 3)
n = 3
print(n, n ** 0, n ** 1, n ** 2, n ** 3)
n = 4
print(n, n ** 0, n ** 1, n ** 2, n ** 3)
n = 5
print(n, n ** 0, n ** 1, n ** 2, n ** 3)












