def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("====================================")


def leerOpcion():
    opcion = 0
    opcionValida = False
    while not opcionValida:
        try:
            opcion = int(input("Ingrese una opción: "))
            if 1 <= opcion <= 6:
                opcionValida = True
            else:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")
    return opcion


def validarCodigo(codigo):
    tieneEspacio = False
    tieneNumero = False
    for caracter in codigo:
        if caracter == " ":
            tieneEspacio = True
        if caracter.isdigit():
            tieneNumero = True
    return len(codigo) >= 6 and not tieneEspacio and tieneNumero


def validarNombre(nombre):
    return len(nombre.strip()) > 0


def validarPlan(plan):
    return plan.upper() in ["A", "B", "C"]


def validarMeses(meses):
    return 1 <= meses <= 12


def calcularTotal(plan, meses):
    planMayus = plan.upper()
    valorMensual = 0
    if planMayus == "A":
        valorMensual = 40000
    elif planMayus == "B":
        valorMensual = 32000
    elif planMayus == "C":
        valorMensual = 25000

    subtotal = valorMensual * meses
    porcentajeDescuento = 0

    if meses >= 6:
        if planMayus == "A" or planMayus == "B":
            porcentajeDescuento = 20
        else:
            porcentajeDescuento = 12
    elif 3 <= meses < 6:
        if planMayus == "A" or planMayus == "B":
            porcentajeDescuento = 10
        else:
            porcentajeDescuento = 5

    descuento = subtotal * porcentajeDescuento // 100
    matricula = 0 if planMayus == "A" else 10000
    return subtotal - descuento + matricula


def buscarSocio(lista, codigo):
    codigoBuscado = codigo.lower()
    for i in range(len(lista)):
        if lista[i]["codigo"].lower() == codigoBuscado:
            return i
    return -1


def registrarSocio(lista):
    codigo = ""
    codigoValido = False
    while not codigoValido:
        codigo = input("Ingrese código del socio: ")
        if validarCodigo(codigo):
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    if buscarSocio(lista, codigo) != -1:
        print(f"El código '{codigo}' ya se encuentra registrado.")
        return

    nombre = ""
    nombreValido = False
    while not nombreValido:
        nombre = input("Ingrese nombre del socio: ")
        if validarNombre(nombre):
            nombreValido = True
        else:
            print("¡Nombre inválido! No puede estar vacío.")

    plan = ""
    planValido = False
    while not planValido:
        plan = input("Ingrese plan (A, B o C): ")
        if validarPlan(plan):
            plan = plan.upper()
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    meses = 0
    mesesValido = False
    while not mesesValido:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarMeses(meses):
                mesesValido = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    total = calcularTotal(plan, meses)
    nuevoSocio = {
        "codigo": codigo,
        "nombre": nombre,
        "plan": plan,
        "meses": meses,
        "total": total,
        "vip": False
    }
    lista.append(nuevoSocio)
    print(f"Socio registrado con éxito. Total a pagar: ${total}")


def actualizarVip(lista):
    for socio in lista:
        if socio["total"] >= 150000:
            socio["vip"] = True
        else:
            socio["vip"] = False
    print("Estado VIP actualizado.")


def mostrarSocios(lista):
    actualizarVip(lista)
    if len(lista) == 0:
        print("No hay socios registrados.")
    else:
        print("=== LISTA DE SOCIOS ===")
        for i in range(len(lista)):
            socio = lista[i]
            estado = "VIP" if socio["vip"] else "REGULAR"
            print(f"Código: {socio['codigo']}")
            print(f"Nombre: {socio['nombre']}")
            print(f"Plan: {socio['plan']}")
            print(f"Meses: {socio['meses']}")
            print(f"Total pagado: ${socio['total']}")
            print(f"Estado: {estado}")
            if i < len(lista) - 1:
                print("*" * 40)


# Programa principal
listaSocios = []
print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

opcionElegida = 0
while opcionElegida != 6:
    mostrarMenu()
    opcionElegida = leerOpcion()

    if opcionElegida == 1:
        registrarSocio(listaSocios)
    elif opcionElegida == 2:
        codigoBuscar = input("Ingrese código a buscar: ")
        posicion = buscarSocio(listaSocios, codigoBuscar)
        if posicion != -1:
            socioEncontrado = listaSocios[posicion]
            print(f"Socio encontrado en la posición {posicion}:")
            print(f"Código: {socioEncontrado['codigo']} | Nombre: {socioEncontrado['nombre']} | Plan: {socioEncontrado['plan']} | Meses: {socioEncontrado['meses']} | Total: ${socioEncontrado['total']}")
        else:
            print(f"El socio con código '{codigoBuscar}' no se encuentra registrado.")
    elif opcionElegida == 3:
        codigoEliminar = input("Ingrese código del socio a eliminar: ")
        posicion = buscarSocio(listaSocios, codigoEliminar)
        if posicion != -1:
            listaSocios.pop(posicion)
            print("Socio eliminado correctamente.")
        else:
            print(f"El socio con código '{codigoEliminar}' no se encuentra registrado.")
    elif opcionElegida == 4:
        actualizarVip(listaSocios)
    elif opcionElegida == 5:
        mostrarSocios(listaSocios)
    elif opcionElegida == 6:
        print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")
