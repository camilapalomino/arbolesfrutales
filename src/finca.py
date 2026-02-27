from .node import Node

class Finca:
    def __init__(self):
        self.root = None

    def insertar(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self._insertar_rec(self.root, data)

    def _insertar_rec(self, current, data):
        if data.id < current.data.id:
            if current.left is None:
                current.left = Node(data)
            else:
                self._insertar_rec(current.left, data)
        else:
            if current.right is None:
                current.right = Node(data)
            else:
                self._insertar_rec(current.right, data)

    def inorder(self):
        elementos = []
        self._inorder_rec(self.root, elementos)
        return elementos

    def _inorder_rec(self, node, elementos):
        if node:
            self._inorder_rec(node.left, elementos)
            elementos.append(node.data)
            self._inorder_rec(node.right, elementos)

    # 🔍 BUSCAR
    def buscar(self, id):
        return self._buscar_rec(self.root, id)

    def _buscar_rec(self, node, id):
        if node is None:
            return None
        
        if node.data.id == id:
            return node.data
        
        if id < node.data.id:
            return self._buscar_rec(node.left, id)
        else:
            return self._buscar_rec(node.right, id)

    # 📊 PRODUCCIÓN TOTAL
    def produccion_total(self):
        return self._produccion_rec(self.root)

    def _produccion_rec(self, node):
        if node is None:
            return 0
        
        return (
            node.data.produccion_anual
            + self._produccion_rec(node.left)
            + self._produccion_rec(node.right)
        )

    # 📏 ALTURA
    def altura(self):
        return self._altura_rec(self.root)

    def _altura_rec(self, node):
        if node is None:
            return 0
        
        return 1 + max(
            self._altura_rec(node.left),
            self._altura_rec(node.right)
        )