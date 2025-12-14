class PriorityQueue:

    def __init__(self):
        self.queue = []

    def __len__(self):
        return len(self.queue)

    def is_empty(self):
        return len(self.queue) == 0

    def enqueue(self, item, priority):
        if not isinstance(priority, int):
            raise TypeError("Priority must be an integer.")
        new_item = (priority, item)
        if self.is_empty() or priority >= self.queue[-1][0]:
            self.queue.append(new_item)
            print(f"Enqueued: '{item}' with priority {priority} at the end.")
            return
        for i, (p, _) in enumerate(self.queue):
            if priority < p:
                self.queue.insert(i, new_item)
                print(f"Enqueued: '{item}' with priority {priority} at position {i}.")
                return

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty. Nothing to dequeue.")
            return None
        priority, item = self.queue.pop(0)
        print(f"Dequeued: '{item}' (Priority: {priority}).")
        return item

    def peek(self):
        if self.is_empty():
            return None
        return self.queue[0][1]

    def __repr__(self):
        return "PriorityQueue([{}])".format(", ".join(
            f"('{item}', P:{priority})" for priority, item in self.queue))
    
#Testes:

if __name__ == "__main__":

    #A Prioridade 1 é a mais alta, 5 é mais baixa.
    printer_queue = PriorityQueue()
    print(printer_queue)

    printer_queue.enqueue("document_c.pdf", 3) 
    printer_queue.enqueue("image_d.jpg", 5)   
    printer_queue.enqueue("report_a.docx", 1)  
    printer_queue.enqueue("data_b.csv", 3)     
    
    print(printer_queue)

    #A ordem de saída deve ser a.docx, document_c.pdf, data_b.csv, image_d.jpg
    while not printer_queue.is_empty():
        printer_queue.dequeue()

    print(printer_queue)