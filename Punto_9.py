#9. Calculadora de Índice de Masa Corporal (IMC)
# Solicita el peso (kg) y la altura (m) del usuario. Calcula el IMC (𝐼𝑀𝐶 = peso/ alturaIMC=peso/altura2) y clasifícalo:
#• < 18.5<18.5: Bajo peso
#• 18.5 − 24.918.5−24.9: Normal
#• 25.0 − 29.925.0−29.9: Sobrepeso
#≥ 30.0≥30.0: Obesidad

peso = float(input('¿Cuanto pesas?: '))
estatura = float(input('¿Cuanto mides?: '))

IMC = (peso / (estatura ** 2))

if peso <= 0 or estatura <= 0 :
  print('ERROR: Los valores no son correctos')

elif IMC < 18.5 :
  print('Bajo peso')

elif IMC > 18.5 and IMC < 24.9:
  print('Normal')

elif IMC > 19 and IMC < 29.9:
  print('Sobrepeso')

else :
  print('Obesidad')