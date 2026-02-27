#6. Verificador de Año Bisiesto
#Escribe un programa	que	determine si un	año	proporcionado por el usuario es	 bisiesto. Un año es bisiesto si es divisible por 4.

año = float(input('Escriba el año: '))

if año < 0 :
    print('¡Error!: Los años no pueden ser negativos')

elif ((año % 4 == 0) and (año %100 != 0)) or (año % 400 == 0):
    print('El año si es bisiesto')

else :
    print('El año no es bisiesto')