class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    
    def __init__(self):
        self.root = None
    
    def insert(self, value):

        if self.root is None:
            self.root = TreeNode(value)
            print(f"Valor {value} inserido como raiz")
            return True
        
        return self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node, value):
        if value < node.value:
            #Vai para a esquerda
            if node.left is None:
                node.left = TreeNode(value)
                print(f"Valor {value} inserido à esquerda de {node.value}")
                return True
            else:
                return self._insert_recursive(node.left, value)
        else:
            #Vai para a direita
            if node.right is None:
                node.right = TreeNode(value)
                print(f"Valor {value} inserido à direita de {node.value}")
                return True
            else:
                return self._insert_recursive(node.right, value)
    
    def delete(self, value):
        self.root, removed = self._delete_recursive(self.root, value)
        
        if removed:
            print(f"Valor {value} removido com sucesso")
        else:
            print(f"Valor {value} não encontrado na árvore")
        
        return removed
    
    def _delete_recursive(self, node, value):
        if node is None:
            return None, False
        
        removed = False
        
        if value < node.value:
            #Busca na subárvore esquerda
            node.left, removed = self._delete_recursive(node.left, value)
        elif value > node.value:
            #Busca na subárvore direita
            node.right, removed = self._delete_recursive(node.right, value)
        else:
            #Encontrou o nó a ser removido
            removed = True
            
            #Caso 1: Nó folha
            if node.left is None and node.right is None:
                return None, True
            
            #Caso 2: Nó com apenas um filho
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            
            #Caso 3: Nó com dois filhos
            successor = self._find_min(node.right)
            node.value = successor.value
            node.right, _ = self._delete_recursive(node.right, successor.value)
        
        return node, removed
