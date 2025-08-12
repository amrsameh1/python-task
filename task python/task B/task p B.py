from itertools import product

def maximize_it():
    K, M = map(int, input().split())
    
    lists = []
    for _ in range(K):
        elements = list(map(int, input().split()))[1:]
        lists.append(elements)
    
    max_s = 0
    
    for combination in product(*lists):
        current_sum = sum(x*x for x in combination)
        current_mod = current_sum % M
        
        if current_mod > max_s:
            max_s = current_mod
            
            if max_s == M - 1:
                break
    
    print(max_s)

maximize_it()
