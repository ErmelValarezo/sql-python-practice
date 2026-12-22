# Conjuntos iniciales
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# Ejercicios: Nivel 1

# 1. Encuentra la longitud del conjunto it_companies
print('Length of it_companies:', len(it_companies))

# 2. Agrega 'Twitter' a it_companies
it_companies.add('Twitter')
print(it_companies)

# 3. Inserta varias empresas IT a it_companies de una sola vez
it_companies.update(['Foxconn', 'Nvidia', 'Huawei'])
print(it_companies)

# 4. Elimina una empresa de it_companies
it_companies.remove('IBM')
print(it_companies)

# 5. ¿Cuál es la diferencia entre remove() y discard()?
# remove() lanza un KeyError si el elemento no existe en el conjunto.
# discard() intenta eliminar el elemento y, si no existe, no lanza ningún error.

# Ejercicios: Nivel 2

# 1. Concatena A y B
union_set = A.union(B)
print('Union A | B:', union_set)

# 2. Encuentra la intersección entre A y B
intersection_ab = A.intersection(B)
print('Intersection A & B:', intersection_ab)

# 3. ¿Es A un subconjunto de B?
is_subset = A.issubset(B)
print('Is A subset of B:', is_subset)

# 4. ¿Son A y B conjuntos disjuntos?
is_disjoint = A.isdisjoint(B)
print('Are A and B disjoint:', is_disjoint)

# 5. Combina A con B y viceversa
union_ab = A.union(B)
union_ba = B.union(A)
print('A union B:', union_ab)
print('B union A:', union_ba)

# 6. ¿Cuál es la diferencia simétrica entre A y B?
symmetric_diff = A.symmetric_difference(B)
print('Symmetric difference:', symmetric_diff)

# 7. Elimina los conjuntos por completo
del A
del B

# Ejercicios: Nivel 3

# 1. Convierte la lista de edades a un conjunto y compara la longitud de la lista y la del conjunto: ¿cuál es mayor?
age_set = set(age)
print('List length:', len(age))  # La lista es mayor porque conserva duplicados
print('Set length:', len(age_set))

# 2. Explica la diferencia entre estos tipos de datos: cadena, lista, tupla y conjunto
# str (cadena): secuencia ordenada e inmutable de caracteres de texto; permite duplicados.
# list (lista): colección ordenada y mutable de elementos de cualquier tipo; permite duplicados.
# tuple (tupla): colección ordenada e inmutable de elementos de cualquier tipo; permite duplicados.
# set (conjunto): colección desordenada y mutable de elementos únicos; no permite duplicados.

# 3. Para la frase "Soy profesor, me gusta motivar y enseñar a las personas." ¿cuántas palabras únicas tiene?
phrase = 'Soy profesor, me gusta motivar y enseñar a las personas.'
words = phrase.split()
unique_words = set(words)
print('Unique words count:', len(unique_words))
