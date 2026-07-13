#___UTILIDADES___
def validar_entero_positivo(msj):
    while True:
        try:
            num = int(input(f"{msj}: "))
            if num>0:
                return num
            else:
                print("Este número no es positivo, por favor, intente de nuevo: \n")    
        except:
            print("Este no es un número entero, por favor, intente de nuevo: \n")

def validar_entero_0oMayor(msj):
    while True:
        try:
            num = int(input(f"{msj}:"))
            if num>=0:
                return num
            else:
                print("Este número no es positivo, por favor, intente de nuevo: \n")    
        except:
            print("Este no es un número entero, por favor, intente de nuevo: \n")

def validar_str(msj):
    while True:
        texto = (input(f"{msj}")).lower()
        texto = texto.replace(" ","")
        if texto != "":
            return texto
        else:
            print("Este texto no es válido, por favor, intente de nuevo: \n")


#___VALIDACIONES ESPECIFICAS PARA AGREGAR PELICULAS___

def validar_codigo(msj):
    msj = msj.replace(" ","")
    if msj != "":
        if msj not in peliculas:
            return True
        else:
            return False
    else:
        return False

def validar_titulo_genero_idioma(texto):
    texto = texto.lower()
    texto = texto.replace(" ","")
    if texto != "":
        return True
    else:
        return False
    
def validar_duracion_precio(num):
    try:
        num = int(num)
        if num>0:
            return True
        else:
            return False
    except:
        return False

def validar_clasificacion(msj):
    msj = msj.upper()
    if msj not in ("A","B","C"):
        return False
    else:
        return True
        
def validar_3d(msj):
    msj =msj.upper()
    if msj == "S" or "N":
        return True
    else:
        return False

def validar_cupos(num):
    try:
        num = int(num)
        if num>=0:
            return True
        else:
            return False
    except:
        return False


#___LÓGICA___
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================\n")

def leer_opcion():
    while True:
        opc = validar_entero_positivo("Ingrese una opción")
        if opc not in range(1,7):
            print("Este número no es una opción válida.\n")
        else: return opc

def agregar_pelicula(codigo, titulo, genero, duracion_min, clasificacion, idioma, es_3d, precio, cupos):
    if codigo not in peliculas:
        lista1 = [titulo,genero,duracion_min,clasificacion,idioma,es_3d,precio]
        peliculas[codigo]=lista1
        lista2 = [precio,cupos]
        cartelera[codigo]=lista2
        return True
    else:
        return False     

def cupos_genero(genero):
    suma = 0
    genero= genero.lower()
    for pelicula in peliculas:
        if (peliculas[pelicula][1]).lower() == genero:
            suma += cartelera[pelicula][1]
    print(f"\nEl total de cupos acumulados para el género '{genero}' es: {suma} ")

def busqueda_precio(p_min,p_max):
    for pelicula in cartelera:
        if (cartelera[pelicula][0] > p_min) and (cartelera[pelicula][0]<p_max):
            print(peliculas[pelicula])

def buscar_codigo(codigo):
    for pelicula in cartelera:
        if pelicula == codigo:
            return True    
    return False

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        for pelicula in cartelera:
            if codigo == pelicula:
                cartelera[pelicula][0] = nuevo_precio
    else:
        False

def eliminar_pelicula(codigo):
    if buscar_codigo(codigo):
        cartelera.pop(codigo)
        peliculas.pop(codigo)
        return True
    else:
        return False


#___MAIN___
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3]
    }

while True:
    mostrar_menu()

    match leer_opcion():
        
        case 1: #Cupos por genero
            gen_a_buscar =validar_str("\nIngrese el nombre del genero deseado: ")
            cupos_genero(gen_a_buscar)
        
        case 2: #Búsqueda de películas por rango de precio
            try:
                p_min = int(input("Ingrese el precio mínimo dispuesto a pagar: $"))
                if p_min <0:
                    print("Error, ingrese un número positivo")
                else:
                    try:
                        p_max = int(input("Ingrese el precio máximo dispuesto a pagar: $"))
                        if p_max<p_min:
                            print("Error, el precio máximo no puede ser menor al mínimo")
                    except:
                        print("Error. No ingresó un dato válido")
            except:
                print("Error. No ingresó un dato válido")

            busqueda_precio(p_min,p_max)

        case 3: #Actualizar precio de pelicula
            movie_code = input("Ingrese el código de la película a actualizar: ")
            new_price = validar_entero_positivo("Ingrese el precio nuevo: $")
            actualizar_precio(movie_code,new_price)

        case 4: #Agregar pelicula
            while True:
                codigo =input("\nIngrese el código de la película: ")
                if validar_codigo(codigo)== False:
                    print("Error")
                    break
                titulo =str(input("Ingrese el título de la película: "))
                if validar_titulo_genero_idioma(titulo)== False:
                    print("Error")
                    break
                genero =input("Ingrese el género de la película: ")
                if validar_titulo_genero_idioma(genero)== False:
                    print("Error")
                    break
                duracion =input("Ingrese la duración de la película: ")
                if validar_duracion_precio(duracion)== False:
                    print("Error")
                    break
                clasificacion =input("Ingrese la clasificación de la película (A,B,C): ")
                if validar_clasificacion(clasificacion)== False:
                    print("Error")
                    break
                idioma =input("Ingrese el idioma de la película: ")
                if validar_titulo_genero_idioma(idioma)== False:
                    print("Error")
                    break
                es_3d =input("¿La función es 3D? (s/n): ")
                if validar_3d(es_3d)== False:
                    print("Error")
                    break
                precio =int(input("Ingrese el precio de la función: $"))
                if validar_duracion_precio(precio)== False:
                    print("Error")
                    break
                cupos =int(input("Ingrese la cantidad de cupos disponibles para esta función: "))
                if validar_cupos(cupos)== False:
                    print("Error")
                    break

                if agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos):
                    print("Película agregada")
                    break
                else:
                    print("El código ya existe")
                    break

        case 5: #Eliminar película
            codigo_movie = input("Ingrese el código de la película a actualizar: ")
            eliminar_pelicula(codigo_movie)

        case 6: #Salir
            print("\nPrograma finalizado.")
            break