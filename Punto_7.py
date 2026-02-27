#7.	Simulador	de	Inicio	de	Sesión
#Crea un programa que tenga un nombre de usuario y una contraseña almacenados en variables. Pide al	usuario	que	ingrese	sus	credenciales y muestra:
#• "Acceso concedido" si ambos coinciden.
#• "Contraseña incorrecta" si el usuario existe	pero la	clave no.
#• "Usuario	no encontrado" si el nombre de usuario es incorrecto.


# usuario: Thomas_Suarez
# constraseña: 22312009

usuario = str(input('Usuario: '))
contraseña = int(input('Contraseña: '))

if (usuario == 'Thomas_Suarez' and contraseña == 22312009) :
  print("Acceso concedido")

elif (usuario == 'Thomas_Suarez' and not contraseña == 22312009) :
  print("Contraseña incorrecta")

elif (not usuario == 'Thomas_Suarez' and not contraseña == 22312009) :
  print("Usuario no encontrado")

else:
  print('No esta en el sistema')