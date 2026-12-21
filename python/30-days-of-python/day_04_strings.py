# 1. Une las cadenas 'Thirty', 'Days', 'Of', 'Python' en 'Thirty Days Of Python'.
word_0, word_1, word_2, word_3 = 'Thirty', 'Days', 'Of', 'Python'
complete = ' '.join([word_0, word_1, word_2, word_3]) #fly002
print(complete)

# 2. Une las cadenas 'Coding', 'For', 'All' en 'Coding For All'.
word_c, word_f, word_a = 'Coding', 'For', 'All'
complete_c = ' '.join([word_c, word_f, word_a])
print(complete_c)

# 3. Declara la variable company y asignale el valor inicial "Coding For All".
company = 'Coding For All'

# 4. Imprime la variable company usando print().
print(company)

# 5. Usa len() y print() para mostrar la longitud de la cadena company.
print(len(company))

# 6. Usa el método upper() para convertir todos los caracteres a mayúsculas.
print(company.upper())

# 7. Usa el metodo lower() para convertir todos los caracteres a minusculas.
print(company.lower())

# 8. Aplica capitalize(), title() y swapcase() sobre la cadena 'Coding For All'.
print(company.capitalize())
print(company.title())
print(company.swapcase())

# 9. Extrae mediante slicing la primera palabra de 'Coding For All'.
print(company[0:6])

# 10. Usa index, find u otros metodos para comprobar si la cadena 'Coding For All' contiene la palabra 'Coding'.
sub_string = 'Coding'
print(company.index(sub_string))
print(company.find('Coding'))

# 11. Reemplaza la palabra 'Coding' por 'Python' en 'Coding For All'.
print(company.replace('Coding', 'Python'))

# 12. Reemplaza 'Python for Everyone' por 'Python for All' (usa replace() u otro método).
challenge_12 = 'Python for Everyone'
print(challenge_12.replace('Everyone', 'All'))

# 13. Separa la cadena 'Coding For All' usando espacios como separador.
print(company.split(' '))

# 14. Divide la cadena 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon' por las comas.
string_14 = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(string_14.split(', '))

# 15. ¿Qué carácter está en el índice 0 de 'Coding For All'?
print(company[0])
# El caracter C

# 16. ¿Cuál es el índice del último carácter de 'Coding For All'?
last_index = len(company) - 1
print(last_index)

# 17. ¿Qué carácter está en el índice 10 de 'Coding For All'?
print(company[10])

# 18. Crea una sigla (acronimo) a partir de 'Python For Everyone'.
word_18 = challenge_12.split()  # ['Python', 'for', 'Everyone']
first = word_18[0][0]
second = word_18[1][0]
third = word_18[2][0]
acronym = (first + second + third).upper()
print(acronym)

# 19. Crea una sigla a partir de 'Coding For All'.
word_19 = company.split()
first_19 = word_19[0][0]
second_19 = word_19[1][0]
third_19 = word_19[2][0]
acronym_19 = (first_19 + second_19 + third_19).upper()
print(acronym_19)

# 20. Usando index, determina la primera aparicion de la letra 'C' en 'Coding For All'.
sub_string_20 = 'C'
print(company.index(sub_string_20))

# 21. Usando index, determina la primera aparicion de la letra 'F' en 'Coding For All'.
sub_string_21 = 'F'
print(company.index(sub_string_21))

# 22. Usa rfind para determinar la ultima aparicion de 'l' en 'Coding For All People'.
print('Coding For All People'.rfind('l'))  # 19

# 23. Usa index o find para encontrar la primera aparicion de la palabra 'because' en: 'You cannot end a sentence with because because because is a conjunction'.
sentence = 'You cannot end a sentence with because because because is a conjunction'
sub_string_23 = 'because'
print(sentence.find(sub_string_23))

# 24. Usa rindex para encontrar la ultima aparicion de la palabra 'because' en: 'You cannot end a sentence with because because because is a conjunction'.
print(sentence.rindex(sub_string_23))

# 25. Elimina la frase 'because because because' de: 'You cannot end a sentence with because because because is a conjunction'.
print(sentence.replace('because because because ', ''))

# 26. Encuentra la primera aparicion de la palabra 'because' en: 'You cannot end a sentence with because because because is a conjunction'.
print(sentence.find('because'))

# 27. Elimina la frase 'because because because' de la oracion anterior.
print(sentence.replace('because because because ', ''))

# 28. ¿La cadena 'Coding For All' empieza con la subcadena 'Coding'?
print(company.startswith('Coding'))

# 29. ¿La cadena 'Coding For All' termina con la subcadena 'coding'?
print(company.endswith('coding'))

# 30. Elimina los espacios en blanco a la izquierda y derecha de la cadena ' Coding For All '.
company_space = ' Coding For All '
print(company_space.strip())

# 31. Usando isidentifier(), ¿cuál de las siguientes devuelve True?
challenge_31 = '30DaysOfPython'
challenge_31_2 = 'thirty_days_of_python'
print(challenge_31.isidentifier())
print(challenge_31_2.isidentifier())

# 32. Dada la lista ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon'], unela en una cadena separada por espacios.
frameworks = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
result = ' '.join(frameworks)
print(result)

# 33. Usa la secuencia de escape de nueva línea para separar las siguientes oraciones:
# \n
print('I am enjoying this challenge.\nI just wonder what is next.')

# 34. Usa la secuencia de tabulacion para mostrar:
# \t
print('Name\tAge\tCountry\tCity')
print('Ermel\t20\tEcuador\tCuenca')

# 35. Usa un método de formateo de cadenas para imprimir:
radius = 10
area = 3.14 * radius ** 2
formatted_area = f'The area of a circle with radius {radius} is {area:.2f} meters square.'
print(formatted_area)

# 36. Usa un metodo de formateo de cadenas para imprimir:
a = 8
b = 6
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')
