# Ejercicios: Nivel 1

# 1. Crea una tupla vacía
empty_tuple = ()

# 2. Crea una tupla con los nombres de tus hermanos y hermanas (pueden ser ficticios)
brothers = ('Steeven', 'Sebastian', 'Ermel')
sisters = ('Sofia', 'Valentina', 'Gabriela')

# 3. Concatena las tuplas de hermanos y asignalas a siblings
siblings = brothers + sisters

# 4. ¿Cuantos hermanos tienes?
print(len(siblings))

# 5. Modifica la tupla de siblings y anade los nombres de tus padres; asignala a family_members
parents = ('Ermel', 'Diana')
family_members = siblings + parents
print(family_members)

# Ejercicios: Nivel 2

# 1. Extrae los hermanos y los padres desde family_members
siblings_extracted = family_members[:-2]
parents_extracted = family_members[-2:]
print(siblings_extracted)
print(parents_extracted)

# 2. Crea las tuplas fruits, vegetables y animal_products. Concatena las tres tuplas y asignalas a la variable food_stuff_tp
fruits = ('orange', 'apple', 'banana', 'strawberry', 'pear')
vegetables = ('carrot', 'broccoli', 'tomato', 'cucumber', 'corn')
animal_products = ('milk', 'cheese', 'yogurt', 'meat', 'wool')
food_stuff_tp = fruits + vegetables + animal_products

# 3. Convierte la tupla food_stuff_tp en la lista food_stuff_lt
food_stuff_lt = list(food_stuff_tp)

# 4. Extrae los elementos del medio desde la tupla food_stuff_tp o la lista food_stuff_lt
center_foods = len(food_stuff_tp) // 2
middle_item = food_stuff_tp[center_foods]
print('Center:', middle_item)

# 5. Extrae las primeras tres y las ultimas tres entradas de la lista food_stuff_lt
first_three = food_stuff_lt[:3]
last_three = food_stuff_lt[-3:]
print(first_three)
print(last_three)

# 6. Elimina completamente la tupla food_stuff_tp
del food_stuff_tp

# 7. Comprueba si existen los elementos:
nordic_countries = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')

# - Verifica si 'Estonia' esta en la tupla nordic_countries
print('Estonia' in nordic_countries)

# - Verifica si 'Iceland' esta en la tupla nordic_countries
print('Iceland' in nordic_countries)
