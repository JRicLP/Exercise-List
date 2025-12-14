#Como a questão pede para implementarmos uma Fila Circular a partir de um Deque, vou utilizar a implementação nativa
#de Deque do Python para poder criar a Fila com base nela

from collections import deque

class CircularQueue:
    def __init__(self, max_size):
        if max_size <= 0:
            raise ValueError("Size should be a positive value")
        
        self.queue = deque(maxlen = max_size)
        self.max_size = max_size

    def enqueue(self, element):
        self.queue.append(element)

    def dequeue(self):
        
        if not self.queue:
            raise ValueError("The queue is empty")
        
        removed_element = self.queue.popleft()
        return removed_element

    def display(self):
        print(f"Queue size: (Size {len(self.queue)}/{self.max_size}): {list(self.queue)}")