class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

    def __repr__(self):
        return f"Node({self.data})"

class Deque:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0

    def add_last(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove_last(self):
        if self.is_empty():
            raise IndexError("Cannot remove from an empty Deque.")
        node_to_remove = self.tail
        if self.size == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = node_to_remove.prev
            self.tail.next = None
        self.size -= 1
        return node_to_remove.data
    
    def add_first(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1

    def remove_first(self):
        if self.is_empty():
            raise IndexError("Cannot remove from an empty Deque.")
        node_to_remove = self.head
        if self.size == 1:
            self.head = None
            self.tail = None
        else:
            self.head = node_to_remove.next
            self.head.prev = None
        self.size -= 1
        return node_to_remove.data

    def __repr__(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(str(current.data))
            current = current.next
        return "Deque: [ " + " <-> ".join(nodes) + " ]"

class Browser:

    def __init__(self):
        self.history = Deque()
        self.forward_stack = []

    def visit(self, url):
        print(f"Visiting: {url}")
        self.history.add_last(url)
        self.forward_stack.clear()
        self.show_status()

    def go_back(self):
        if len(self.history) < 2:
            print("Cannot go back. No previous page.")
            return
        current_page = self.history.remove_last()
        self.forward_stack.append(current_page)
        print("Going back...")
        self.show_status()

    def go_forward(self):
        if not self.forward_stack:
            print("Cannot go forward. No forward page.")
            return
        next_page = self.forward_stack.pop()
        self.history.add_last(next_page)
        print("Going forward...")
        self.show_status()
    
    def show_status(self):
        current_page = self.history.tail.data if not self.history.is_empty() else "None"
        print(f"  Current Page: {current_page}")
        print(f"  Back History: {self.history}")
        print(f"  Forward Stack: {self.forward_stack}\n")

#Testes:

if __name__ == "__main__":
    browser = Browser()

    #1. Navegando em algumas páginas
    browser.visit("google.com")
    browser.visit("youtube.com")
    browser.visit("wikipedia.org")

    # 2. Voltando 2 vezes
    browser.go_back()
    browser.go_back()

    # 3. Forçando a volta
    browser.go_back()

    # 4. Avançando 1 vez
    browser.go_forward()

    # 5. Visitando uma nova página
    browser.visit("uol.com.br")

    # 6. Forçando o avanço
    browser.go_forward() 