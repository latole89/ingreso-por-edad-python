# Paso 1: Solicitar al usuario que ingrese la edad de cliente.

edad = int(input("Por favor, ingresa tu edad: "))

# Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca.

permitido = True
if edad >= 18:
    permitido = True
else:
    permitido = False

# Paso 3: Mostar al usuario si su cliente puede o no ingresar a la discoteca.

if permitido:
    print ("Puedes ingresar a la discoteca")
else: 
    print ("Lo sentimos mucho, no se puede ingresar a a la discoteca siendo menor de edad")


    