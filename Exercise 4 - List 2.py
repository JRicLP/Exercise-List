class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, element):
        new_node = Node(element)
        
        new_node.next = self.top
        self.top = new_node

        self.size += 1

    def pop(self):
        #Verificando se a Pilha está vazia:
        if self.size == 0:
            raise ValueError("The Stack is empty")
        #Caso contrário, continuamos com o procedimento de remoção:
        removed_element = self.top.data
        
        self.top = self.top.next

        self.size -= 1

        return removed_element
    
    def peek(self):
        if self.size == 0:
            raise ValueError("The Stack is empty")
        
        return self.top.data
    
    def inverse_stack(self):

        if len(self) <= 1:
            return self
        
        reverse_stack = Stack()

        while self.size > 0:
            reverse_stack.push(self.pop())

        self.top = reverse_stack.top
        self.size = reverse_stack.size

        return self
            