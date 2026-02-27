import json
from src.models import ArbolFrutal
from src.finca import Finca

def cargar_datos(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    finca = Finca()   # ← AQUÍ se crea la instancia
    
    datos = cargar_datos("data/dataset.json")

    for item in datos:
        arbol = ArbolFrutal(**item)
        finca.insertar(arbol)

    print("🌳 Árboles en orden por ID:")
    for arbol in finca.inorder():
        print(arbol)

    print("\n🔍 Buscar árbol con ID 4:")
    resultado = finca.buscar(4)
    print(resultado if resultado else "No encontrado")

    print("\n📊 Producción total:")
    print(finca.produccion_total(), "kg")

    print("\n📏 Altura del árbol:")
    print(finca.altura())

if __name__ == "__main__":
    main()