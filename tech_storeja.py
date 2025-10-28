
# techstore_simplificado_nombres.py
# Versión con nombres de empleados actualizados.

from typing import List, Dict, Optional

productos: List[Dict] = [
    {"id": 1, "nombre": "Laptop Lenovo", "marca": "Lenovo", "categoria": "Computadores", "precio": 3200.0, "stock": 5, "disponible": True},
    {"id": 2, "nombre": "iPhone 13", "marca": "Apple", "categoria": "Telefonos", "precio": 4200.0, "stock": 2, "disponible": True},
    {"id": 3, "nombre": "Samsung Galaxy S22", "marca": "Samsung", "categoria": "Telefonos", "precio": 3500.0, "stock": 0, "disponible": False},
    {"id": 4, "nombre": "Laptop HP Pavilion", "marca": "HP", "categoria": "Computadores", "precio": 2800.0, "stock": 3, "disponible": True},
    {"id": 5, "nombre": "iPad Air", "marca": "Apple", "categoria": "Tablets", "precio": 2500.0, "stock": 4, "disponible": True},
]

empleados: List[Dict] = [
    {"id": 1, "nombre": "Juan Herrera", "departamento": "Ventas", "activo": True},
    {"id": 2, "nombre": "Laura Rosales", "departamento": "Bodega", "activo": True},
    {"id": 3, "nombre": "Daniel Motoa", "departamento": "Ventas", "activo": False},
    {"id": 4, "nombre": "Mateo Ibarra", "departamento": "Servicio", "activo": True},
]

def _normalizar_texto(txt: Optional[str]) -> str:
    return (txt or "").strip().lower()

def _imprimir_lista(items: List[Dict], vacio_msg: str = "No se encontraron resultados.") -> None:
    if not items:
        print(vacio_msg)
        return
    for i, it in enumerate(items, start=1):
        print(f"{i:>2}. " + " | ".join(f"{k}: {v}" for k, v in it.items()))
    print(f"Total: {len(items)}")

def buscar_producto_por_nombre(nombre: str) -> List[Dict]:
    n = _normalizar_texto(nombre)
    return [p for p in productos if n in _normalizar_texto(p.get("nombre"))]

def buscar_producto_por_id(id_producto: int) -> Optional[Dict]:
    for p in productos:
        if p.get("id") == id_producto:
            return p
    return None

def buscar_producto_por_categoria(categoria: str) -> List[Dict]:
    c = _normalizar_texto(categoria)
    return [p for p in productos if _normalizar_texto(p.get("categoria")) == c]

def buscar_productos_disponibles() -> List[Dict]:
    return [p for p in productos if p.get("disponible", False) and p.get("stock", 0) > 0]

def buscar_por_marca(marca: str) -> List[Dict]:
    m = _normalizar_texto(marca)
    return [p for p in productos if _normalizar_texto(p.get("marca")) == m]

def buscar_por_rango_precios(min_precio: float, max_precio: float) -> List[Dict]:
    if min_precio > max_precio:
        min_precio, max_precio = max_precio, min_precio
    return [p for p in productos if min_precio <= float(p.get("precio", 0)) <= max_precio]

def buscar_empleado_por_nombre(nombre: str) -> List[Dict]:
    n = _normalizar_texto(nombre)
    return [e for e in empleados if n in _normalizar_texto(e.get("nombre"))]

def buscar_empleado_por_departamento(departamento: str) -> List[Dict]:
    d = _normalizar_texto(departamento)
    return [e for e in empleados if _normalizar_texto(e.get("departamento")) == d]

def buscar_empleados_activos() -> List[Dict]:
    return [e for e in empleados if e.get("activo", False)]

def _input_float(msg: str) -> float:
    while True:
        try:
            return float(input(msg).replace(",", "."))
        except ValueError:
            print("Por favor, ingresa un número válido.")

def _input_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Por favor, ingresa un entero válido.")

def menu_productos() -> None:
    while True:
        print("\n--- MENÚ PRODUCTOS ---")
        print("1) Listar todos")
        print("2) Buscar por nombre")
        print("3) Buscar por ID")
        print("4) Buscar por categoría")
        print("5) Ver disponibles")
        print("6) Buscar por marca")
        print("7) Buscar por rango de precios")
        print("0) Volver")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            _imprimir_lista(productos, "No hay productos cargados.")
        elif opcion == "2":
            _imprimir_lista(buscar_producto_por_nombre(input("Nombre: ")))
        elif opcion == "3":
            p = buscar_producto_por_id(_input_int("ID: "))
            _imprimir_lista([p] if p else [], "No existe un producto con ese ID.")
        elif opcion == "4":
            _imprimir_lista(buscar_producto_por_categoria(input("Categoría: ")))
        elif opcion == "5":
            _imprimir_lista(buscar_productos_disponibles(), "No hay productos disponibles.")
        elif opcion == "6":
            _imprimir_lista(buscar_por_marca(input("Marca: ")))
        elif opcion == "7":
            min_p = _input_float("Precio mínimo: ")
            max_p = _input_float("Precio máximo: ")
            _imprimir_lista(buscar_por_rango_precios(min_p, max_p), "No hay productos en ese rango.")
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")

def menu_empleados() -> None:
    while True:
        print("\n--- MENÚ EMPLEADOS ---")
        print("1) Listar todos")
        print("2) Buscar por nombre")
        print("3) Buscar por departamento")
        print("4) Ver activos")
        print("0) Volver")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            _imprimir_lista(empleados, "No hay empleados cargados.")
        elif opcion == "2":
            _imprimir_lista(buscar_empleado_por_nombre(input("Nombre: ")))
        elif opcion == "3":
            _imprimir_lista(buscar_empleado_por_departamento(input("Departamento: ")))
        elif opcion == "4":
            _imprimir_lista(buscar_empleados_activos(), "No hay empleados activos.")
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")

def menu_principal() -> None:
    while True:
        print("\n=== TECHSTORE ===")
        print("1) Productos")
        print("2) Empleados")
        print("0) Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            menu_productos()
        elif opcion == "2":
            menu_empleados()
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu_principal()
