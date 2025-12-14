class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __repr__(self):
        return str(self.data)

class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, element):
        if self.head:
            pointer = self.head
            while pointer.next is not None:
                pointer = pointer.next
            pointer.next = Node(element)
        else:
            self.head = Node(element)
        self._size += 1

    def __len__(self):
        return self._size
    
    def __getitem__(self, index):
        pointer = self._getnode(index)
        if pointer:
            return pointer.data
        else:
            raise IndexError("List index out of range")

    def __setitem__(self, index, element):
        pointer = self._getnode(index)
        if pointer:
            pointer.data = element
        else:
            raise IndexError("List index out of range")
        
    def index(self, element):
        pointer = self.head
        position = 0
        while pointer is not None:
            if pointer.data == element:
                return position
            pointer = pointer.next
            position += 1
        raise ValueError(f"{element} is not in list")
        
    def insert(self, index, element):
        node = Node(element)
        if index == 0:
            node.next = self.head
            self.head = node
        else:
            pointer = self._getnode(index - 1)
            node.next = pointer.next
            pointer.next = node
        self._size += 1
                
    def _getnode(self, index):
        pointer = self.head
        for i in range(index):
            if pointer:
                pointer = pointer.next
            else:
                raise IndexError("List index out of range")
        return pointer
    
    def remove(self, element):
        if self.head is None:
            raise ValueError(f"{element} is not in list")
        elif self.head.data == element:
            self.head = self.head.next
            self._size -= 1
        else:
            ancestor = self.head
            pointer = self.head.next
            while pointer is not None:
                if pointer.data == element:
                    ancestor.next = pointer.next
                    self._size -= 1
                    return
                ancestor = pointer
                pointer = pointer.next
        raise ValueError(f"{element} is not in list")

    def __repr__(self):
        r = ""
        pointer = self.head
        while pointer is not None:
            r = r + str(pointer.data) + " -> "
            pointer = pointer.next
        return r
        
    def __str__(self):
        return self.__repr__()

    def remove_duplicate_items(self):
        if self.head is None:
            return "The list is empty"
        verified_values = set()
        ancestor = None
        pointer = self.head
        while pointer is not None:
            if pointer.data in verified_values:
                ancestor.next = pointer.next
                self._size -= 1
            else:
                verified_values.add(pointer.data)
                ancestor = pointer
            pointer = pointer.next

#Teste:
lista1 = LinkedList()
elementos1 = [1, 2, 1, 3, 4, 2, 3]
for el in elementos1:
    lista1.append(el)
print(f"Lista Original:     {lista1}")
lista1.remove_duplicate_items()
print(f"Lista Modificada:   {lista1}")
print(f"Resultado esperado: 1 -> 2 -> 3 -> 4 -> ")
assert len(lista1) == 4
