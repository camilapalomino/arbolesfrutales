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