#trabajando con enteros
my_int_1 = 56
my_int_2 = -4
print(type(my_int_1))
print(type(my_int_2))
#suma de enteros
my_int_1 = 56
my_int_2 = 12
sum_ints = my_int_1 + my_int_2
print('Integer addition: ', sum_ints)
#resta con enteros
my_int_1 = 56
my_int_2 = 12
diff_ints = my_int_1 - my_int_2
print('Integer subtraction: ', diff_ints)
#multiplicacion con enteros:
my_int_1 = 12
my_int_2 = 4
product_ints = my_int_1 * my_int_2
print('Integer multiplication: ', product_ints)
#division con enteros
my_int_1 = 56
my_int_2 = 12
div_ints = my_int_1 / my_int_2
print('Division: ', div_ints)

#Trabajando con floats
#los floats representan numeros en forma de punto flotante,
#incluyendo el cero, como 3.14, -0.5 o 0.0

my_float_1 = -12.0
my_float_2 = 4.9
print(type(my_float_1))
print(type(my_float_2))

#suma Flotantes
my_float_1 = 5.4
my_float_2 = 12.0
float_addition = my_float_1 + my_float_2
print('Float addition: ', float_addition)
#resta con flotantes
my_float_1 = 5.4
my_float_2 = 12.0
float_subtraction = my_float_2 - my_float_1
print('Float subtraction: ', float_subtraction)
#multiplicacion con flotantes
my_float_1 = 5.4
my_float_2 = 12.0
float_multiplication = my_float_2 * my_float_1
print('Float multiplication: ', float_multiplication)
#division con flotantes
my_float_1 = 5.4
my_float_2 = 12.0
float_division = my_float_2 / my_float_1
print('Float division: ', float_division)

#Mezcalando enteros y floats
#si se suma un entero y un flotante, el resultado automaticamente se convierte en flotante
my_int = 56
my_float = 5.4
sum_int_and_float = my_int + my_float
print(type(sum_int_and_float))

#Realizando operaciones aritmeticas complejas
#tambien puedes realizar aritmeticos mas complejos, como obtener el residuo de dos numeros con el operador modulo,
#division con redondeo hacia abajo y exponentiacion con tanto enteros como flotantes.
#el operador modulo ½ devuelve el residuo del valor de la izquierda se divide entre el valor de la derecha
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

mod_ints = my_int_1 % my_int_2
mod_floats = my_float_2 % my_float_1
print('Integer modulo: ', mod_ints)
print('Float modulo: ', mod_floats)

#la division entera divide dos numeros y devuelve el entero mas grandes
#menor o igual al resultado. esto se hace con el operador de doble barra iclinada //
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0
floor_div_ints = my_int_1 // my_int_2
floor_div_floats = my_float_2 // my_float_1
print('Integer division: ', floor_div_ints)
print('Float division: ', floor_div_floats)

#La exponentiacion eleva un numero a la potencia de otro, y se hace con el operador doble asterisco **
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0
exp_ints = my_int_1 ** my_int_2
exp_floats = my_float_1 ** my_float_2
print('Integer exponencial: ', exp_ints)
print('Float exponencial: ', exp_floats)

#Convertir datos en enteros o floats
#la funcion float() devuelve un numeri de punto flotante construido a partir del numero dado:
my_int_1 = 56
my_float_1 = float(my_int_1)

print(my_float_1)
print(type(my_float_1))

#La funcion int() devuelve un entero construido a partir del numero dado:
my_float = 12.92563
my_int = int(my_float)
print(my_int)
print(type(my_int))

#tambien se puede usar las mismas funciones incorporadas para convertir una cadena de texto en un flotante o entero
my_str_int = '45'
my_str_float = '7.8'
converted_int = int(my_str_int)
converted_float = float(my_str_float)
print(converted_int, type(converted_int))
print(converted_float, type(converted_float))

#la funcion float() tambien puede crear un valor especial que representa el infinito positivo cuando le pasas la cadena 'inf'.
#el infinito positivo es mayor que cualquier entero o float finito:
infinity = float('inf')
print(infinity)
print(type(infinity))

#round() redondea un numero a un numero especificado de lugares decimales.
#por defecto esta funcion redondea al entero mas cercano y devuelve un numero entero sin lugares decimales
my_int_1 = 4.798
my_int_2 = 4.253

rounded_int_1 = round(my_int_1)
rounded_int_2 = round(my_int_2,1)

print(rounded_int_1)
print(rounded_int_2)

#abs() devuelve el valor absoluto de un numero
num = -15

absolute_value = abs(num)
print(absolute_value)

#pow() eleva un numero a la potencia de otro o realiza exponentiacion modular.
result_1 = pow(2,3)
print(result_1)
result_2 = pow(2,3,5)
print(result_2)

