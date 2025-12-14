def two_sum(values_list: list, objective: int):
    seen_numbers = set()

    for number in values_list:
        complement = objective - number

        if complement in seen_numbers:
            return True, (complement, number)

        seen_numbers.add(number)
    
    return False, None

#Complexidade do algoritmo: A complexidade de tempo desse algoritmo será O(n), pois, no nosso pior caso, ou seja, no caso
#em que nenhuma soma do valor dos pares resulte em nosso objetivo, teremos percorrido a lista de valores apenas 1 vez, ou seja,
#depende da entrada.