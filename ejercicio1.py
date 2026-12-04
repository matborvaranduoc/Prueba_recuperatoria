cantidadCotizaciones = 0
cantidadValida = False

while not cantidadValida:
    try:
        cantidadCotizaciones = int(input("Ingrese cantidad de cotizaciones: "))
        if cantidadCotizaciones > 0:
            cantidadValida = True
        else:
            print("¡Error! Ingrese un número entero positivo.")
    except ValueError:
        print("¡Error! Ingrese un número entero positivo.")

sociosVip = 0
sociosRegulares = 0
montoTotalCotizado = 0

for i in range(1, cantidadCotizaciones + 1):
    print(f"--- Cotización {i} ---")

    codigoSocio = ""
    codigoValido = False
    while not codigoValido:
        codigoSocio = input("Ingrese código del socio: ")
        tieneEspacio = False
        tieneNumero = False

        for caracter in codigoSocio:
            if caracter == " ":
                tieneEspacio = True
            if caracter.isdigit():
                tieneNumero = True

        if len(codigoSocio) >= 6 and not tieneEspacio and tieneNumero:
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    planSocio = ""
    planValido = False
    while not planValido:
        planSocio = input("Ingrese plan (A, B o C): ").upper()
        if planSocio in ["A", "B", "C"]:
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    mesesContratar = 0
    mesesValido = False
    while not mesesValido:
        try:
            mesesContratar = int(input("Ingrese meses a contratar (1 a 12): "))
            if 1 <= mesesContratar <= 12:
                mesesValido = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    valorMensual = 0
    if planSocio == "A":
        valorMensual = 40000
    elif planSocio == "B":
        valorMensual = 32000
    elif planSocio == "C":
        valorMensual = 25000

    subtotal = valorMensual * mesesContratar
    porcentajeDescuento = 0

    if mesesContratar >= 6:
        if planSocio == "A" or planSocio == "B":
            porcentajeDescuento = 20
        else:
            porcentajeDescuento = 12
    elif 3 <= mesesContratar < 6:
        if planSocio == "A" or planSocio == "B":
            porcentajeDescuento = 10
        else:
            porcentajeDescuento = 5

    descuento = subtotal * porcentajeDescuento // 100
    matricula = 0 if planSocio == "A" else 10000
    totalPagar = subtotal - descuento + matricula

    if totalPagar >= 150000:
        clasificacion = "Socio VIP"
        sociosVip += 1
    else:
        clasificacion = "Socio Regular"
        sociosRegulares += 1

    montoTotalCotizado += totalPagar
    print(f"Total a pagar: ${totalPagar} - {clasificacion}")

print("=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {sociosVip}")
print(f"Socios regulares: {sociosRegulares}")
print(f"Monto total cotizado: ${montoTotalCotizado}")
