def validar_codigo(codigo):
    return codigo.strip() != "" and codigo.upper() not in productos

def validar_texto(texto):
    return texto.strip() != ""

def validar_peso(peso_kg):
    return peso_kg > 0

def validar_sn(sn):
    return sn in ["s","n"]

def validar_precio(precio):
    return precio > 0

def validar_unidades(unidades):
    return unidades > 0

productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
} 
stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}

def unidades_categorias(categoria):
    total_productos = 0
    cat = categoria.lower()
    
    for codigo in productos:
        if productos[codigo][1] == cat.lower():
            if codigo in stock:
                total_productos = total_productos + stock[codigo][1]   
    print(f"Total de productos: {total_productos}")
        
def busqueda_precio(p_min, p_max):
    r = []

    for codigo in stock:
        precio = stock[codigo][0]
        stocks = stock[codigo][1]
        
        if precio >= p_min and precio <= p_max and stocks > 0:
            for codigo in productos:
                nombre = productos[codigo][0]
                form = print(f"{nombre}--{codigo}")
                r.append(form)

def actualizar_precio(codigo, nuevo_precio):
    codigoo = codigo.upper()
    if codigoo in stock:
        stock[codigoo][0] == nuevo_precio
        return True
    return False

def eliminar_producto(codigo):
    codi = codigo.upper()
    if codi in productos and codi in stock:
        productos.pop(codi)
        stock.pop(codi)
        return True
    return False

def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    codigoo = codigo.upper()
    if codigo in productos:
        return False
    
    impor = True if es_importado == "s" else False
    cacho = True if es_para_cachorro == "s" else False

    productos[codigoo][nombre,categoria,marca,peso_kg,impor,cacho]
    stock[codigoo][precio,unidades]
    return True
    
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")
    
while True:
    menu()
    
    try:
        op = int(input("Ingrese opcion: "))

        if op == 1:
            cat = input("Ingrese categoria a consultar: ")
            unidades_categorias(cat)

        elif op == 2:
            try:
                p_min = int(input("Ingrese precio minimo: "))
                p_max = int(input("Ingrese precio maximo desde 6000: "))
                
                if p_min >= 0 and p_max >= 6000 and p_min <= p_max:
                    busqueda_precio(p_min,p_max)
                else:
                    print("No hay productos encontrados")              
            except ValueError:
                print("Error: Debe ingresar un dato valido")
                
        elif op == 3:
            while True:
                cod = input("Ingrese codigo del producto: ")
                try:
                    p_nuevo = int(input("Ingrese nuevo precio: "))
                    if p_nuevo > 0:
                        if actualizar_precio(cod,p_nuevo):
                            print("Precio actualizado")
                        else:
                            print("El codigo no existe")
                    else:
                        print("Debe ingresar un dato mayor a 0")
                except ValueError:
                    print("Error: Debe ingresar un dato valido")
                otro = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if otro == "n":
                    break
        elif op == 4:
            cod = input("Ingrese codigo del producto: ")
            nom = input("Ingrese nombre: ")
            cat = input("Ingrese categoria: ")
            mar = input("Ingrese marca: ")
            
            try:
                peso = float(input("Ingrese peso (Kg): "))
                impor = input("¿Es importado? (s/n): ").lower()
                cacho = input("¿Es para cachorro? (s/n): ").lower()
                precio = int(input("Ingrese precio: "))
                uni = int(input("Ingrese unidades: "))
                
                if not validar_codigo(cod):
                    print("Error: Código vacío o ya existente.")
                elif not validar_texto(nom):
                    print("Error: El nombre no puede estar vacío.")
                elif not validar_texto(cat):
                    print("Error: La categoria no puede estar vacío.")
                elif not validar_texto(mar):
                    print("Error: La marca no puede estar vacío.")
                elif not validar_peso(peso):
                    print("Error: El peso debe ser un entero mayor a 0.")
                elif not validar_sn(impor):
                    print("Error: Debe responder con (s/n).")
                elif not validar_sn(cacho):
                    print("Error: Debe responder con (s/n).")
                elif not validar_precio(precio):
                    print("Error: El precio debe ser mayor a 0.")
                elif not validar_unidades(uni):
                    print("Error: Las unidades deben ser mayor a 0.")
                else:
                    if agregar_producto(cod, nom, cat, mar, peso, impor, cacho, precio, uni):
                        print("Producto agregado")
                    else:
                        print("El código ya existe")
                
            except ValueError:
                print("Error:")
                
        elif op == 5:
            cod = input("Ingrese codigo del producto: ")
            if eliminar_producto(cod):
                print("Producto eliminado")
            else:
                print("No existe este producto")
                            
        elif op == 6:
            print("Programa finalizado")
            break
        
    except ValueError:
        print("Error: Debe ingresar una opcion valida")