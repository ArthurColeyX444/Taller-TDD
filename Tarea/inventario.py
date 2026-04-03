inventario = {}

# ===== REGISTRAR =====
def registrar(nombre, cantidad):
    if nombre not in inventario:
        inventario[nombre] = cantidad

# ===== ACTUALIZAR =====
def actualizar(nombre, cantidad):
    if nombre in inventario:
        inventario[nombre] = cantidad

# ===== CONSULTAR =====
def consultar(nombre):
    if nombre in inventario:
        return inventario[nombre]

# ===== LISTAR =====
def listar():
    return list(inventario.keys())


# ===== PRUEBAS =====

# Registrar
registrar("arroz", 10)
print("Registrar:", "OK" if "arroz" in inventario else "FALLA")

# Actualizar
actualizar("arroz", 20)
print("Actualizar:", "OK" if inventario["arroz"] == 20 else "FALLA")

# Consultar
print("Consultar:", "OK" if consultar("arroz") == 20 else "FALLA")

# Listar
print("Listar:", "OK" if "arroz" in listar() else "FALLA")