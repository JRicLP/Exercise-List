import random
import time
import sys
import matplotlib.pyplot as plt

# Aumenta o limite de recursão para suportar o Pior Caso do Quick Sort em listas grandes
sys.setrecursionlimit(60000)


#Quick Sort:
def quick_sort(lista):
  
  # Chama a função recursiva passando a lista inteira
  _quick_sort_recursivo(lista, 0, len(lista) - 1)
  return lista

def _quick_sort_recursivo(lista, inicio, fim):
  # O caso base da recursão: se a sublista tem 0 ou 1 elemento,
  # ela já está ordenada.
  if inicio < fim:
    # 1. Particiona a lista e obtém o índice onde o pivô se estabeleceu.
    #    O pivô agora está em sua posição final correta.
    indice_pivo = _particionar(lista, inicio, fim)

    # 2. Chama recursivamente a função para a sublista à esquerda do pivô.
    _quick_sort_recursivo(lista, inicio, indice_pivo - 1)

    # 3. Chama recursivamente a função para a sublista à direita do pivô.
    _quick_sort_recursivo(lista, indice_pivo + 1)

def _particionar(lista, inicio, fim):
  """
  Função que particiona a lista em torno de um pivô.
  Todos os elementos menores que o pivô vão para a esquerda,
  e os maiores para a direita.
  """
  # Estratégia: escolher o último elemento como pivô.
  pivo = lista[fim]
  
  # 'i' é um ponteiro para a posição final do último elemento
  # que foi identificado como menor ou igual ao pivô.
  i = inicio - 1

  # Percorre a sublista do início ao penúltimo elemento.
  for j in range(inicio, fim):
    # Se o elemento atual for menor ou igual ao pivô...
    if lista[j] <= pivo:
      # ...incrementa o ponteiro 'i'...
      i += 1
      # ...e troca o elemento em 'i' com o elemento em 'j'.
      # Isso efetivamente move os elementos menores para o início da sublista.
      lista[i], lista[j] = lista[j], lista[i]

  # Ao final do loop, todos os elementos de 'inicio' até 'i' são
  # menores ou iguais ao pivô. A posição correta do pivô é 'i + 1'.
  # Trocamos o pivô (que está em lista[fim]) para esta posição.
  lista[i + 1], lista[fim] = lista[fim], lista[i + 1]

  # Retorna o índice onde o pivô foi colocado.
  return i + 1

#Bubble Sort:

def bubble_sort(lista):
  
  # Obtém o número de elementos na lista
  n = len(lista)

  # O loop externo percorre a lista inteira. A cada iteração deste loop,
  # o próximo maior elemento "flutua" para sua posição correta no final da lista.
  for i in range(n):
    # Usamos uma variável para verificar se alguma troca foi feita nesta passagem.
    # Se nenhuma troca ocorrer, a lista já está ordenada e podemos parar.
    houve_troca = False

    # O loop interno compara os elementos adjacentes.
    # O range diminui a cada iteração de 'i', pois os maiores elementos
    # já estão sendo movidos para o final da lista.
    for j in range(0, n-i-1):
      # Compara o elemento atual com o próximo
      if lista[j] > lista[j+1]:
        # Se o elemento atual for maior que o próximo, realiza a troca.
        # Esta é uma forma idiomática em Python para trocar valores.
        lista[j], lista[j+1] = lista[j+1], lista[j]
        # Marca que uma troca foi realizada nesta passagem
        houve_troca = True

    # Se nenhuma troca foi feita na passagem interna, a lista está ordenada.
    # O 'break' interrompe o loop principal para economizar tempo.
    if not houve_troca:
      break

  return lista

#Insertion Sort:

def insertion_sort(lista):
  # O loop externo começa do segundo elemento (índice 1) e vai até o final.
  # Consideramos o primeiro elemento (índice 0) como a sublista ordenada inicial.
  for i in range(1, len(lista)):
    # 'chave' é o elemento que vamos inserir na posição correta
    # dentro da sublista ordenada.
    chave = lista[i]

    # 'j' é o índice do último elemento da sublista ordenada (à esquerda da chave).
    j = i - 1

    # Este loop while move os elementos da sublista ordenada que são maiores
    # que a 'chave' uma posição para a direita.
    # Ele continua enquanto 'j' não tiver chegado ao início da lista
    # e enquanto a 'chave' for menor que o elemento em lista[j].
    while j >= 0 and chave < lista[j]:
      # Desloca o elemento para a direita
      lista[j + 1] = lista[j]
      # Decrementa 'j' para comparar com o próximo elemento à esquerda
      j -= 1

    # Após o loop, 'j+1' é a posição correta para inserir a 'chave'.
    # Isso ocorre porque o loop para quando encontramos um elemento menor ou igual
    # à chave (ou quando chegamos ao início da lista).
    lista[j + 1] = chave

  return lista

#Merge Sort:

def merge_sort(lista):
  """
  Esta função ordena uma lista de elementos numéricos em ordem crescente
  utilizando o algoritmo Merge Sort.

  Args:
    lista: Uma lista de números (inteiros ou floats) a ser ordenada.

  Returns:
    Uma NOVA lista ordenada. O Merge Sort clássico não ordena "in-place".
  """
  # Condição de parada da recursão: se a lista tiver 0 ou 1 elemento,
  # ela já está ordenada por definição.
  if len(lista) <= 1:
    return lista

  # --- 1. FASE DE DIVISÃO ---
  # Encontra o meio da lista para dividi-la em duas.
  meio = len(lista) // 2
  
  # Chama recursivamente o merge_sort para a metade esquerda.
  metade_esquerda = merge_sort(lista[:meio])
  
  # Chama recursivamente o merge_sort para a metade direita.
  metade_direita = merge_sort(lista[meio:])

  # --- 2. FASE DE MESCLAGEM (CONQUISTA) ---
  # Após as chamadas recursivas retornarem as metades ordenadas,
  # a função 'mesclar' as combina em uma única lista ordenada.
  return mesclar(metade_esquerda, metade_direita)

def mesclar(esquerda, direita):
  """
  Função auxiliar que mescla duas listas já ordenadas.
  """
  lista_resultado = []
  i_esquerda, i_direita = 0, 0

  # Percorre ambas as listas, comparando seus elementos.
  while i_esquerda < len(esquerda) and i_direita < len(direita):
    # Compara o elemento atual da esquerda com o da direita.
    if esquerda[i_esquerda] < direita[i_direita]:
      # Se o da esquerda for menor, adiciona-o à lista de resultado.
      lista_resultado.append(esquerda[i_esquerda])
      i_esquerda += 1
    else:
      # Caso contrário, adiciona o elemento da direita.
      lista_resultado.append(direita[i_direita])
      i_direita += 1

  # Após o loop, uma das listas pode ainda ter elementos restantes.
  # Adiciona todos os elementos restantes da lista esquerda (se houver).
  lista_resultado.extend(esquerda[i_esquerda:])
  
  # Adiciona todos os elementos restantes da lista direita (se houver).
  lista_resultado.extend(direita[i_direita:])

  return lista_resultado

#Selection Sort:

def selection_sort(lista):

  # Obtém o número de elementos na lista
  n = len(lista)

  # O loop externo percorre toda a lista, exceto o último elemento,
  # pois ele já estará em sua posição correta ao final.
  # A variável 'i' representa o início da parte não ordenada da lista.
  for i in range(n):
    # Assume que o menor elemento está no início da parte não ordenada.
    indice_do_menor = i

    # O loop interno percorre a parte não ordenada da lista (de i+1 até o fim)
    # para encontrar o verdadeiro menor elemento.
    for j in range(i + 1, n):
      # Compara o elemento atual 'j' com o menor encontrado até agora.
      if lista[j] < lista[indice_do_menor]:
        # Se encontrar um elemento menor, atualiza o índice do menor.
        indice_do_menor = j

    # Após encontrar o menor elemento da parte não ordenada,
    # troca-o de lugar com o elemento no início da parte não ordenada (posição 'i').
    # Esta é a forma idiomática em Python para trocar valores.
    lista[i], lista[indice_do_menor] = lista[indice_do_menor], lista[i]

  return lista

#Heap Sort:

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

#Testes:

def executar_testes():
  #Configs:
  tamanhos = [1000, 10000, 20000, 30000, 40000, 50000]

  algoritmos = {"Bubble sort": bubble_sort,
                "Selection sort": selection_sort,
                "Insertion sort": insertion_sort,
                "Merge sort": merge_sort,
                "Quick sort": quick_sort,
                "Heap sort": heap_sort
   }
  
  resultados_random = {nome: [] for nome in algoritmos}

  print("=== INICIANDO TESTE 1: Listas Randômicas ===")
  print("Nota: Isso pode levar alguns minutos devido aos algoritmos O(n^2)...")

  for n in tamanhos:
    print(f"\nGerando lista de tamanho {n}...")
    lista_base = [random.randint(0, 100000) for _ in range(n)]

    for nome, func in algoritmos.items():
        # IMPORTANTE: Passamos uma cópia ([:]) para não ordenar a lista original
        lista_teste = lista_base[:] 

        inicio = time.time()
        func(lista_teste)
        fim = time.time()
            
        tempo_execucao = fim - inicio
        resultados_random[nome].append(tempo_execucao)
    print(f"   -> {nome}: {tempo_execucao:.4f} seg")

    # --- Plotagem do Gráfico 1 (Randômico) ---
    plt.figure(figsize=(12, 6))
    for nome, tempos in resultados_random.items():
        plt.plot(tamanhos, tempos, marker='o', label=nome)
    
    plt.title('Comparação de Algoritmos de Ordenação (Listas Aleatórias)')
    plt.xlabel('Tamanho da Lista (N)')
    plt.ylabel('Tempo de Execução (Segundos)')
    plt.legend()
    plt.grid(True)
    plt.savefig('resultado_randomico.png')
    print("\nGráfico 1 salvo como 'resultado_randomico.png'")
    
    # --- Teste 2: Lista Descendente (Pior Caso) ---
    print("\n=== INICIANDO TESTE 2: Lista Descendente (50.000 elementos) ===")
    lista_descendente = list(range(50000, 0, -1))
    tempos_desc = {}

    for nome, func in algoritmos.items():
        lista_teste = lista_descendente[:]
        print(f"Executando {nome}...")
        
        inicio = time.time()
        try:
            func(lista_teste)
            fim = time.time()
            tempos_desc[nome] = fim - inicio
        except RecursionError:
            print("   -> Erro de Recursão!")
            tempos_desc[nome] = 0 # Marca como falha visualmente se ocorrer

        print(f"   -> Tempo: {tempos_desc[nome]:.4f} seg")

    # --- Plotagem do Gráfico 2 (Descendente) ---
    plt.figure(figsize=(10, 6))
    barras = plt.bar(tempos_desc.keys(), tempos_desc.values(), color=['red', 'green', 'blue', 'cyan', 'magenta', 'orange'])
    plt.title('Comparação: Lista Invertida (Descendente) - 50.000 Elementos')
    plt.ylabel('Tempo (Segundos)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('resultado_descendente.png')
    print("\nGráfico 2 salvo como 'resultado_descendente.png'")
    plt.show()

if __name__ == "__main__":
    executar_testes()
