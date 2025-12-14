class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def is_valid_binary_tree(root):
    if root is None:
        return True, "Árvore vazia é válida"
    
    visited = set()
    
    def dfs(node, parent=None):

        if node is None:
            return True, ""
        
        #Verificando se o nó já foi visitado
        if id(node) in visited:
            return False, f"Ciclo detectado no nó com valor {node.value}"
        
        visited.add(id(node))
        
        #Contando os filhos
        children_count = 0
        children = []
        
        if hasattr(node, 'left') and node.left is not None:
            children_count += 1
            children.append(('left', node.left))
        
        if hasattr(node, 'right') and node.right is not None:
            children_count += 1
            children.append(('right', node.right))
        
        #Verificando propriedade 2 filhos
        if children_count > 2:
            return False, f"Nó com valor {node.value} possui mais de 2 filhos"
        
        for child_name, child in children:
            valid, error_msg = dfs(child, node)
            if not valid:
                return False, error_msg
        
        return True
    
    is_valid, error_msg = dfs(root)
    
    if is_valid:
        return True, f"Árvore binária válida com {len(visited)} nós"
    else:
        return False, error_msg


def is_connected_tree(root, total_nodes=None):

    if root is None:
        return True, "Árvore vazia", 0
    
    accessible_nodes = set()
    
    def count_accessible(node):
        if node is None:
            return
        
        accessible_nodes.add(id(node))
        
        if hasattr(node, 'left'):
            count_accessible(node.left)
        if hasattr(node, 'right'):
            count_accessible(node.right)
    
    count_accessible(root)
    nodes_count = len(accessible_nodes)
    
    if total_nodes is not None and nodes_count != total_nodes:
        return False, f"Apenas {nodes_count} de {total_nodes} nós são acessíveis", nodes_count
    
    return True, f"Todos os {nodes_count} nós são acessíveis", nodes_count
