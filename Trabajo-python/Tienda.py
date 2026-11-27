"""Sistema de compra en una tienda"""

#Datos del cliente
name = input("Deme su Nomble: ").capitalize()
edad = int(input("Deme su edad: "))

#verificando si el cliente es mayor o menor de edad
if edad >= 18:
    print("Puede pasar...")
    print("Eres mayor de edad")
else:
    print("No puede pasar")
    print("Eres menor de edad")

#productos
productos = {
    "arroz" : 1500,
    "aceite" : 1600,
    "salami" : 950,
    "sopita" : 500,
    "huevos" : 150,
    "pepinos" : 120
}

#productos disponibres
print("-----productos disponibles-----")

for producto, precio in productos.items():
    print(f"{producto} -- ${precio}")

print("-------------------------------")

#Elegir producto
producto = input("Ingrese el producto que desea comprar: ").lower()
cantidad = int(input("Ingrese la cantidad: "))

#verificar producto

if producto in productos:
    print("producto: disponible gracias por la compra.")
    precio = productos[producto]
    subtotal = precio * cantidad

    print(f"Precio: ${precio}")
    print(f"Cantidad: {cantidad}")
    print(f"Subtotal: RD${subtotal}")

 #Descuento del 10% si ases una compla mayor de 5000
    if subtotal >= 5000:
        DESCUENTO = subtotal * 0.10
    else:
        DESCUENTO = 0

    total = subtotal - DESCUENTO

    print("------Resumen de la compra------")

    print(f"Cliente: {name}")
    print(f"Edad: {edad}")
    print(f"Producto: {producto}")
    print(f"Cantidad: {cantidad}")
    print(f"Precio unitario: RD${precio}")
    print(f"Subtotal: RD${subtotal}")
    print(f"Descuento: RD${DESCUENTO}")
    print(f"Total: RD${total}")

    print("Gracias por su compra,", name)

else:
    print("Error: producto no disponible")
