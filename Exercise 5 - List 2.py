#Em 1 eu crio uma Pilha padrão, em 2 eu utilizo um Deque para criar a Pilha:

from collections import deque

#1:
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None 
        self._size = 0 
    
    def push(self, element): 
        new_node = Node(element) 
        new_node.next = self.top 
        self.top = new_node
        self._size += 1 
    
    def pop(self): 
        if self._size > 0:
            removed_node = self.top 
            self.top = self.top.next
            self._size -= 1
            return removed_node.data 
        else:
            raise IndexError("The Stack is empty")

    def peek(self): 
        if self.top is None:
            raise ValueError("The Stack is empty")
        else: 
            return self.top.data
    
    def __repr__(self):
        r = ""
        pointer = self.top
        while pointer is not None:
            r = r + str(pointer.data) + "\n"
        return r
    
    def __str__(self): 
        return self.__repr__()
    
#2:
class DequeStack:
    def __init__(self):
        self._data = deque()

    def push(self, element):
        self._data.append(element)

    def pop(self):
        if len(self._data) > 0:
            return self._data.pop()
        else:
            raise IndexError("The Stack is empty")

    def peek(self):
        if len(self._data) > 0:
            return self._data[-1]
        else:
            raise IndexError("Cannot peek at an empty Stack")
    
    def __str__(self):
        return f"DequeStack({list(self._data)})"

#Criando as duas pilhas:
linked_list_stack = Stack()
deque_stack = DequeStack()

#Inserçã
linked_list_stack.push(10)
linked_list_stack.push(20)
linked_list_stack.push(30)
deque_stack.push(10)
deque_stack.push(20)
deque_stack.push(30)

print("Stack with Linked List:\n" + str(linked_list_stack))
print(f"Stack with Deque: {deque_stack}\n")

#Remoção
removed_stack = linked_list_stack.pop()
removed_deque_stack = deque_stack.pop()

print(f"Stack: {removed_stack}")
print(f"Stack Deque: {removed_deque_stack}\n")

print("Stack with Linked List:\n" + str(linked_list_stack))
print(f"Stack with Deck: {deque_stack}")


#Teoricamente, ambas as estruturas possuem a mesma complexidade de tempo para suas ações, ou seja, O(1). Porém, como a biblioteca collections
#é uma biblioteca que utiliza implementações em C, naturalmente por C ser uma linguagem compilada, ela será mais eficiente que Python, a qual
#é uma linguagem interpretada.