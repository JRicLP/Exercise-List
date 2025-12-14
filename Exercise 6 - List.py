class Node:
    def __init__(self, idade):
        self.idade = idade
        self.next = None
    
    def __repr__(self):
        return f"({self.idade})"

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, idade):
        node = Node(idade)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def __len__(self):
        return self._size
    
    def insert(self, index, idade):
        if index < 0 or index > self._size:
            raise IndexError("The index is out of range")
        node = Node(idade)
        if index == 0:
            node.next = self.head
            self.head = node
            if self._size == 0:
                self.tail = node
        else:
            ancestor = self._getnode(index - 1)
            node.next = ancestor.next
            ancestor.next = node
            if node.next is None:
                self.tail = node
        self._size += 1

    def _getnode(self, index):
        if index < 0 or index >= self._size:
             raise IndexError("Index is out of range")
        pointer = self.head
        for i in range(index):
            pointer = pointer.next
        return pointer

    def __repr__(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(str(current))
            current = current.next
        return " -> ".join(nodes) + " -> None"
        
    def __str__(self):
        return self.__repr__()
    
    def merge_linked_list(list_one, list_two):
        merge_list = LinkedList()
        pointer_one = list_one.head
        pointer_two = list_two.head
        while pointer_one is not None and pointer_two is not None:
            if pointer_one.idade <= pointer_two.idade:
                merge_list.append(pointer_one.idade)
                pointer_one = pointer_one.next
            else:
                merge_list.append(pointer_two.idade)
                pointer_two = pointer_two.next
        while pointer_one is not None:
            merge_list.append(pointer_one.idade)
            pointer_one = pointer_one.next
        while pointer_two is not None:
            merge_list.append(pointer_two.idade)
            pointer_two = pointer_two.next
            
        return merge_list
    
#Testes:

if __name__ == "__main__":
    
    def create_list(idades):
        lista = LinkedList()
        for idade in idades:
            lista.append(idade)
        return lista

    lista1 = create_list([21, 34, 45, 50])
    lista2 = create_list([19, 28, 48, 65])
    print(f"Lista 1: {lista1}")
    print(f"Lista 2: {lista2}")
    
    lista_mesclada1 = LinkedList.merge_linked_list(lista1, lista2)
    resultado_esperado1 = "(19) -> (21) -> (28) -> (34) -> (45) -> (48) -> (50) -> (65) -> None"
    
    print(f"Resultado: {lista_mesclada1}")
    print(f"Esperado:  {resultado_esperado1}")
    assert str(lista_mesclada1) == resultado_esperado1

    