class Book:
    def __init__(self, titulo, autor, ano, codigo):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.codigo = codigo
        self.next = None

class BookShelf:
    def __init__(self):
        self.head = None
    
    def add_book(self, titulo, autor, ano, codigo):
        book = Book(titulo, autor, ano, codigo)
        if self.head is None:
            self.head = book
        else:
            pointer = self.head
            while pointer.next is not None:
                pointer = pointer.next
            pointer.next = book
    
    def search_book(self, titulo):
        pointer = self.head
        while pointer is not None:
            if titulo == pointer.titulo:
                return pointer
            pointer = pointer.next
        raise ValueError(f"{titulo} is not in list")
    
    def remove_book(self, codigo):
        pointer = self.head
        ancestor = None
        while pointer is not None and pointer.codigo != codigo:
            ancestor = pointer
            pointer = pointer.next
        if pointer is None:
            raise ValueError(f"{codigo} is not in list")
        elif ancestor is None:
            self.head = self.head.next
        else:
            ancestor.next = pointer.next
    
    def list_of_books(self):
        if self.head is None:
            return "The Book Shelf is empty"
        else:
            pointer = self.head
            counter = 0
            while pointer is not None:
                print(f"{counter} - Título:{pointer.titulo}, Autor:{pointer.autor}, Ano:{pointer.ano}, Código:{pointer.codigo}")
                pointer = pointer.next
                counter += 1

#Testes:

if __name__ == "__main__":

    #1. Criando a estante e vendo se está vazia
    minha_estante = BookShelf()
    minha_estante.list_of_books()

    #2. Adicionando livros
    print("\n--- 2. Adicionando 4 livros ---")
    minha_estante.add_book("A Guerra dos Tronos", "George R. R. Martin", 1996, 101)
    minha_estante.add_book("A Fúria dos Reis", "George R. R. Martin", 1998, 102)
    minha_estante.add_book("A Tormenta de Espadas", "George R. R. Martin", 2000, 103)
    minha_estante.add_book("O Festim dos Corvos", "George R. R. Martin", 2005, 104)
    minha_estante.list_of_books()

    #3. Buscando livros
    print("\n--- 3. Buscando um livro que existe ---")
    try:
        livro_encontrado = minha_estante.search_book("A Tormenta de Espadas")
        print(f"Livro encontrado: {livro_encontrado}")
    except ValueError as e:
        print(e)

    print("\n--- 4. Buscando um livro que NÃO existe ---")
    try:
        minha_estante.search_book("O Vento do Inverno")
    except ValueError as e:
        print(f"Erro esperado: {e}")

    #5.Removendo livros
    print("\n--- 5. Testando a remoção ---")

    #Caso A: Removendo um livro qualquer (código 102)
    minha_estante.remove_book(102)
    minha_estante.list_of_books()

    #Caso B: Removendo o primeiro livro (código 101)
    minha_estante.remove_book(101)
    minha_estante.list_of_books()

    #Caso C: Removendo o último livro (código 104)
    minha_estante.remove_book(104)
    minha_estante.list_of_books()

    #6. Verificando o livro que sobrou e tentando remover um código que não existe
    print("\n--- 6. Verificando o livro restante ---")
    minha_estante.list_of_books()

    print("\n--- 7. Tentando remover um livro que NÃO existe (código 999) ---")
    try:
        minha_estante.remove_book(999)
    except ValueError as e:
        print(f"Erro esperado: {e}")