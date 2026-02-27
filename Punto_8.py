#8. Clasificación de Triángulos Pide al usuario las longitudes de los tres lados de un triángulo. El programa debe determinar si el triángulo es:
#• Equilátero (tres lados iguales).
#• Isósceles (dos lados iguales).
#• Escaleno (ningún lado igual).
#Pista: Primero verifica si los lados pueden formar un triángulo (la suma de dos lados siempre debe ser mayor al tercero).

a = float(input('Valor lado 1: '))
b = float(input('Valor lado 2: '))
c = float(input('Valor lado2 3: '))

if a <= 0 or b <= 0 or c <= 0 :
  print('ERROR: No pueden haber lados negativos ni iguales a 0')

elif a == b and b == c and a == c :
  print('El triangulo es Equilatero')

elif a == b or b == c or a == c :
  print('El triangulo es Isosceles')

else :
  print('El triangulo es Escaleno')