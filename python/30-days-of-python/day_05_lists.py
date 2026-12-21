# Declara una lista vacía
empty_list = []

# Declara una lista con más de 5 elementos
flowers = ['tulips', 'cherry trees', 'roses', 'peonies', 'lilies', 'dahlias', 'gerberas']

# Encuentra la longitud de la lista
print('Number of flowers:', len(flowers))

# Obtén el primer, medio y último elemento de la lista
print(flowers[0])
print(flowers[len(flowers) // 2])
print(flowers[-1])

# Declara una lista llamada mixed_data_types que contenga tu nombre, edad, altura, estado civil y dirección
mixed_data_types = ['Ermel', 20, 1.70, 'Married', 'Colonia el Roble']

# Declara una lista it_companies e inicialízala con: Facebook, Google, Microsoft, Apple, IBM, Oracle y Amazon
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# Imprime la lista usando print()
print(it_companies)

# Imprime el número de empresas en la lista
print('Number of companies:', len(it_companies))

# Imprime la primera, la del medio y la última empresa
print(it_companies[0])
print(it_companies[len(it_companies) // 2])
print(it_companies[-1])

# Cambia el nombre de una de las empresas y vuelve a imprimir la lista
it_companies[0] = 'Binance'
print(it_companies)

# Agrega una empresa IT a it_companies
it_companies.append('IT company')
print(it_companies)

# Inserta una empresa IT en la mitad de la lista
it_companies.insert(len(it_companies) // 2, 'Nuvora')
print(it_companies)

# Cambia el nombre de una empresa en it_companies a mayúsculas (¡excepto IBM!)
it_companies[0] = it_companies[0].upper()
print(it_companies)

# Une it_companies en una cadena usando la cadena '#;  '
joined_companies = '#;  '.join(it_companies)
print(joined_companies)

# Verifica si una empresa existe en it_companies
print('BINANCE' in it_companies)
print('Coca Cola' in it_companies)

# Ordena la lista usando el método sort()
it_companies.sort()
print(it_companies)

# Invierte la lista en orden descendente usando reverse()
it_companies.reverse()
print(it_companies)

# Corta (slice) las primeras 3 empresas de la lista
print(it_companies[:3])

# Corta (slice) las últimas 3 empresas de la lista
print(it_companies[-3:])

# Corta la(s) empresa(s) del medio de la lista
mid_company = len(it_companies) // 2
print(it_companies[mid_company : mid_company + 1])

# Elimina la primera empresa IT de la lista
del it_companies[0]
print(it_companies)

# Elimina la(s) empresa(s) del medio de la lista
del it_companies[3:5]
print(it_companies)

# Elimina la última empresa IT de la lista
del it_companies[-1]
print(it_companies)

# Elimina todas las empresas IT de la lista
del it_companies[0:]
print(it_companies)

# Destruye la lista it_companies
del it_companies

# Concatena las siguientes listas:
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
full_stack = front_end + back_end
print(full_stack)

# Inserta 'Python' y 'SQL' después de 'Redux' en la lista concatenada.
extra_techs = ['Python', 'SQL']
full_stack = front_end + extra_techs + back_end
print(full_stack)

# Ejercicios: Nivel 2
# A continuación, una lista con las edades de 10 estudiantes:
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# Ordena la lista y encuentra la edad máxima y mínima
ages.sort()
min_age = ages[0]
max_age = ages[-1]
print(ages)
print('Min age:', min_age)
print('Max age:', max_age)

# Agrega la edad mínima y máxima nuevamente a la lista
ages.append(min_age)
ages.append(max_age)
print(ages)

# Encuentra la mediana de las edades (un elemento medio o el promedio de dos elementos medios)
ages.sort()
mid_age = len(ages) // 2
center_ages = ages[mid_age - 1 : mid_age + 1]
median_age = sum(center_ages) / 2
print('Median age:', median_age)

# Encuentra la edad promedio (suma de todos los elementos dividida por su cantidad)
average_age = sum(ages) / len(ages)
print('Average age:', average_age)

# Encuentra el rango de edades (máximo - mínimo)
age_range = max_age - min_age
print('Age range:', age_range)

# Compara |min - promedio| y |max - promedio| usando la función abs()
diff_min = abs(min_age - average_age)
diff_max = abs(max_age - average_age)
print('Min diff:', diff_min)
print('Max diff:', diff_max)

# Encuentra el país del medio en la lista de países
countries = [
    'Afghanistan',
    'Albania',
    'Algeria',
    'Andorra',
    'Angola',
    'Antigua and Barbuda',
    'Argentina',
    'Armenia',
    'Australia',
    'Austria',
    'Azerbaijan',
    'Bahamas',
    'Bahrain',
    'Bangladesh',
    'Barbados',
    'Belarus',
    'Belgium',
    'Belize',
    'Benin',
    'Bhutan',
    'Bolivia',
    'Bosnia and Herzegovina',
    'Botswana',
    'Brazil',
    'Brunei',
    'Bulgaria',
    'Burkina Faso',
    'Burundi',
    'Cambodia',
    'Cameroon',
    'Canada',
    'Cape Verde',
    'Central African Republic',
    'Chad',
    'Chile',
    'China',
    'Colombia',
    'Comoros',
    'Congo (Brazzaville)',
    'Congo',
    'Costa Rica',
    "Cote d'Ivoire",
    'Croatia',
    'Cuba',
    'Cyprus',
    'Czech Republic',
    'Denmark',
    'Djibouti',
    'Dominica',
    'Dominican Republic',
    'East Timor (Timor Timur)',
    'Ecuador',
    'Egypt',
    'El Salvador',
    'Equatorial Guinea',
    'Eritrea',
    'Estonia',
    'Ethiopia',
    'Fiji',
    'Finland',
    'France',
    'Gabon',
    'Gambia, The',
    'Georgia',
    'Germany',
    'Ghana',
    'Greece',
    'Grenada',
    'Guatemala',
    'Guinea',
    'Guinea-Bissau',
    'Guyana',
    'Haiti',
    'Honduras',
    'Hungary',
    'Iceland',
    'India',
    'Indonesia',
    'Iran',
    'Iraq',
    'Ireland',
    'Israel',
    'Italy',
    'Jamaica',
    'Japan',
    'Jordan',
    'Kazakhstan',
    'Kenya',
    'Kiribati',
    'Korea, North',
    'Korea, South',
    'Kuwait',
    'Kyrgyzstan',
    'Laos',
    'Latvia',
    'Lebanon',
    'Lesotho',
    'Liberia',
    'Libya',
    'Liechtenstein',
    'Lithuania',
    'Luxembourg',
    'Macedonia',
    'Madagascar',
    'Malawi',
    'Malaysia',
    'Maldives',
    'Mali',
    'Malta',
    'Marshall Islands',
    'Mauritania',
    'Mauritius',
    'Mexico',
    'Micronesia',
    'Moldova',
    'Monaco',
    'Mongolia',
    'Morocco',
    'Mozambique',
    'Myanmar',
    'Namibia',
    'Nauru',
    'Nepal',
    'Netherlands',
    'New Zealand',
    'Nicaragua',
    'Niger',
    'Nigeria',
    'Norway',
    'Oman',
    'Pakistan',
    'Palau',
    'Panama',
    'Papua New Guinea',
    'Paraguay',
    'Peru',
    'Philippines',
    'Poland',
    'Portugal',
    'Qatar',
    'Romania',
    'Russia',
    'Rwanda',
    'Saint Kitts and Nevis',
    'Saint Lucia',
    'Saint Vincent',
    'Samoa',
    'San Marino',
    'Sao Tome and Principe',
    'Saudi Arabia',
    'Senegal',
    'Serbia and Montenegro',
    'Seychelles',
    'Sierra Leone',
    'Singapore',
    'Slovakia',
    'Slovenia',
    'Solomon Islands',
    'Somalia',
    'South Africa',
    'Spain',
    'Sri Lanka',
    'Sudan',
    'Suriname',
    'Swaziland',
    'Sweden',
    'Switzerland',
    'Syria',
    'Taiwan',
    'Tajikistan',
    'Tanzania',
    'Thailand',
    'Togo',
    'Tonga',
    'Trinidad and Tobago',
    'Tunisia',
    'Turkey',
    'Turkmenistan',
    'Tuvalu',
    'Uganda',
    'Ukraine',
    'United Arab Emirates',
    'United Kingdom',
    'United States',
    'Uruguay',
    'Uzbekistan',
    'Vanuatu',
    'Vatican City',
    'Venezuela',
    'Vietnam',
    'Yemen',
    'Zambia',
    'Zimbabwe',
]
middle_index = len(countries) // 2
print('Middle country:', countries[middle_index])

# Divide la lista de países en dos listas iguales (si es par; si no, la primera lista tendrá un país más)
split_index = len(countries) // 2 + 1
first_half = countries[:split_index]
second_half = countries[split_index:]
print('Total countries:', len(countries))
print('First half count:', len(first_half))
print('Second half count:', len(second_half))

# Para la lista ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark'], separa los tres primeros países de los países nórdicos restantes.
selected_countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
china, russia, usa, *nordic_countries = selected_countries
print('First three:', china, russia, usa)
print('Nordic countries:', nordic_countries)

