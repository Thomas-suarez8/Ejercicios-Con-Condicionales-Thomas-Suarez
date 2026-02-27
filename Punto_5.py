#5.Sistema de Descuentos de Tienda.
#Una tienda	ofrece	descuentos basados en el monto de la compra:
#• Si la compra es mayor a $1000, descuento del	20%.
#•Si está entre $500 y $1000, descuento del 10%.
#Si	es menor a $500, no	hay descuento.
#Calcula el	monto final	que	debe pagar el cliente.

n = float(input('Valor total de la compra: '))

if n < 0:
    print(f'El valor total a pagar no puede ser negativo')

if n > 100:
    descuento = n * 0.20
    valor_a_pagar = n - descuento
    print(f'El valor a pagar es: {valor_a_pagar}')

elif n >= 500:
    descuento = n * 0.10
    valor_a_pagar = n - descuento
    print(f'El valor a pagar es: {valor_a_pagar}')

elif n >0:
    print(f'No se puede aplicar descuento')
    print(f'El valor a pagar es: {n}')


