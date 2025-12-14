class Node:
    def __init__(self, idade):
        self.idade = idade
        self.next = None
    def __repr__(self):
        return f"({self.idade} anos)"

class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, idade):
        node = Node(idade)
        if self.head is not None:
            self.tail.next = node
            self.tail = node
            node.next = self.head
        else:
            self.head = node
            self.tail = node
            self.tail.next = self.head
        self._size += 1

    def __len__(self):
        return self._size
        
    def display_list(self):
        if self.head is None:
            return "The list is empty"
        print("Circular List", end="")
        pointer = self.head
        while True:
            print(pointer, end="->")
            pointer = pointer.next
            if pointer == self.head:
                break
        return
    
    def insert_ordered(self, idade):
        inserted_node = Node(idade)
        if self.head is None:
            self.head = inserted_node
            self.tail = inserted_node
            inserted_node.next = inserted_node
            self._size += 1
            return
        elif inserted_node.idade < self.head.idade:
            inserted_node.next = self.head
            self.head = inserted_node
            self.tail.next = self.head
            self._size += 1
            return
        else:
            pointer = self.head
            while pointer.next != self.head and idade > pointer.next.idade:
                pointer = pointer.next
            inserted_node.next = pointer.next
            pointer.next = inserted_node
            if pointer == self.tail:
                self.tail = inserted_node
            self._size += 1

#Testes:

if __name__ == '__main__':
    
    lista_de_idades = CircularLinkedList()
    
    #1: Inserção em Lista Vazia:
    lista_de_idades.insert_ordered(40)
    lista_de_idades.display_list()

    #2: Inserção no Início (Novo Head):
    lista_de_idades.insert_ordered(25)
    lista_de_idades.display_list()

    #3: Inserção no Fim (Novo Tail):
    lista_de_idades.insert_ordered(50)
    lista_de_idades.display_list()

    #4: Inserção no Meio:
    lista_de_idades.insert_ordered(30)
    lista_de_idades.display_list()

    #5: Inserção de Idade Duplicada:
    lista_de_idades.insert_ordered(40)
    lista_de_idades.display_list()
    
    # Verificação final do tamanho da lista
    assert len(lista_de_idades) == 5


