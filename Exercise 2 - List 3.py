#Primeiramente, vamos definir o nosso Método de Sorting
def heap_sort(array):
    #Capturamos o tamanho do Array para utilizá-lo como ponto de partida na execução do nosso Loop
    size_of_array = len(array)
    #Como a visão que o algoritmo Heap deve ter é se basear na organização dos elementos do array
    #na forma de uma Árvore Binária, basicamente, partiremos do maior elemento como se esse fosse
    #a raiz da nossa árvore. Com isso, nesse primeiro loop, estamos construindo a nossa Árvore Binária
    for i in range(size_of_array//2 - 1, -1, -1):
        heapify(array, size_of_array, i)

    #Agora que temos a nossa Árvore montada, iremos começar a extrair os elementos dela de modo a ordenar
    #os elementos um a um
    for i in range(size_of_array - 1, 0, -1):
        #Aqui, estamos movendo a raiz, que é o maior elemento, para o final da nossa ordenação
        array[i], array[0] = array[0], array[i]
        #Como esse processo quebra a árvore, então temos que reajustar ela novamente, de modo que o elemento que irá
        #ficar na raiz, seja o maior elemento
        heapify(array,i,0)
        #Basicamente, chamamos heapify aqui para reordenar a nossa árvore
    #Por fim, retornamos o nosso Array já ordenado
    return array

#Esse é o método reorganizador, o qual iremos utilizar no nosso processo de Sorting
def heapify(array, heap_size, index):
    
    principal = index #Esse é o elemento de base da nossa Árvore, ou seja, consideramos como se fosse a raiz, o topo
    left = 2 * index + 1 #Aqui, estamos definindo os filhos à esquerda da nossa raiz
    right = 2 * index + 2 #Aqui, estamos definindo os filhos à direita da nossa raiz

    #Agora é onde começamos o principal processo do Heap, a partir do qual iremos reorganizar os elementos da nossa árvore
    #comparando os valores entre os filhos e a raiz   

    #Verificando se o filho à esquerda existe e é maior que a raiz
    if left < heap_size and array[left] > array[principal]:
        #Fazemos o ajuste para que este elemento se torne o filho
        principal = left
    
    #Verificando se o filho À direita existe e é maior que a raiz
    if right < heap_size and array[right] > array [principal]:
        #Fazemos o ajuste para que este elemento se torne o filho
        principal = right
    
    if principal != index:
        #Aqui, fazemos a validação para o caso em que um dos filhos seja maior do que o pai, ou seja, trocamos suas posições
        #É a partir desse processo que reorganizamos a nossa árvore, de modo que, os menores elementos fiquem nas folhas
        array[index], array[principal] = array[principal], array[index]
        #Aqui, estaremos reorganizando também as subárvores que descendem da raiz principal
        heapify(array, heap_size, principal)
