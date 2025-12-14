class CircularQueue:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("Capacity must be at least 1.")
        self.capacity = capacity
        self.queue = [None] * capacity
        self.head = 0 
        self.tail = 0  
        self.size = 0  

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def enqueue(self, request_id, file_size):
        if self.is_full():
            print(f"Queue is full. Cannot add request {request_id}.")
            return False
        request = (request_id, file_size)
        self.queue[self.tail] = request
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1
        print(f"Enqueued: Request {request_id} (Size: {file_size}MB).")
        return True

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty. No requests to process.")
            return None
        request = self.queue[self.head]
        self.queue[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        print(f"Dequeued: Servicing Request {request[0]} (Size: {request[1]}MB).")
        return request

    def peek(self):
        if self.is_empty():
            return None
        return self.queue[self.head]

    def __repr__(self):
        if self.is_empty():
            return "CircularQueue(capacity={}, size=0, queue=[])".format(self.capacity)
        items = []
        current_position = self.head
        for _ in range(self.size):
            items.append(str(self.queue[current_position]))
            current_position = (current_position + 1) % self.capacity
            
        return "CircularQueue(capacity={}, size={}, head_at={}, tail_at={}, queue=[{}])".format(self.capacity, self.size, self.head, self.tail, ", ".join(items))
    
#Teste:

if __name__ == "__main__":

    fila_basica = CircularQueue(5)
    fila_basica.enqueue(101, 10)
    fila_basica.enqueue(102, 20)
    print(fila_basica)
    item_removido = fila_basica.dequeue()
    print(f"Item removido da fila: {item_removido}")
    assert item_removido == (101, 10)
    assert len(fila_basica) == 1
    print(f"Estado final da fila: {fila_basica}")
