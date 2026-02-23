import json
from src.models import ArbolFrutal
from src.finca import Finca

def cargar_datos(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    finca = Finca()
    datos = cargar_datos("data/dataset.json")

    for item in datos:
        arbol = ArbolFrutal(**item)
        finca.insertar(arbol)

    print("Árboles en orden por ID:")
    for arbol in finca.inorder():
        print(arbol)

if __name__ == "__main__":
    main()