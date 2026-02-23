class ArbolFrutal:
    def __init__(self, id, nombre, tipo_fruta, edad, produccion_anual):
        self.id = id
        self.nombre = nombre
        self.tipo_fruta = tipo_fruta
        self.edad = edad 
        self.produccion_anual = produccion_anual

    def __repr__(self):
        return f"{self.id} - {self.nombre} ({self.tipo_fruta})"
        