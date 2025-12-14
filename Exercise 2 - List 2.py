#Problema 1:

#Para a constução de um Deck, utilizaremos a Lista Duplamente Encadeada. Seu uso ocorre devido ao fácil acesso
#aos elementos que estão tanto no início como no fim da lista através dos ponteiros de referência Head e Tail, o 
#que é fundamental para a implementação das funções de inserção e remoção no início e fim do Deck.

class DoubleNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class Deck:
    def __init__(self):
        self._size = 0
        self.head = None
        self.tail = None


    def front_insert(self, element):
        new_node = DoubleNode(element)
        #Aqui, vamos verificar se o Deck está vazio:
        if self._size == 0:
            self.head = new_node
            self.tail = new_node
        #Agora, vamos para o caso em que o Deck não está mais vazio:
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        #Atualizando o tamanho do Deck
        self._size += 1
    
    def back_insert(self, element):
        new_node = DoubleNode(element)

        if self._size == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        self._size += 1

    def front_remove(self):
        #Primeiro, iremos verificar se o Deck está vazio:
        if self._size == 0:
            raise ValueError("The deck is empty")
        #Agora que garantimos que o Deck não está vazio, vamos primeiro armazenar o dado do elemento que será removido para retorna-lo:
        removed_element = self.head.data
        #A partir daqui, iniciamos o processo de remoção:
        #Primeiro, verificamos se o Deck só possui 1 elemento.
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        self._size -= 1

        return removed_element
    
    def back_remove(self):
        if self._size == 0:
            raise ValueError("The deck is empty")
        
        removed_element = self.tail.data
        
        if self._size == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        self._size -= 1

        return removed_element
    
def remover_duplicatas(queue: Deck):
    #Primeiro, vamos verificar se não se trata de uma fila vazia ou com 1 elemento, pois
    #nesses casos não há o que fazer.
    if len(queue) <= 1:
         return queue
    #Caso contrário, precisamos analisar a nossa fila.
    seen_elements = set() #Colocamos os elementos já vistos no Set, para não descarta-los caso apareçam novamente
    size_of_queue = len(queue)

    for counter in range(size_of_queue):
        #Pegamos o primeiro elemento para analisar
        element = queue.front_remove()
        if element not in seen_elements:
            seen_elements.add(element) #Como ele ainda não foi visto, adicionamos ao nosso set
            queue.back_insert(element) #Aqui, estamos colocando novamente na lista a primeira ocorrência desse elemento

    return queue
